import pandas as pd
import numpy as np
from scipy.sparse import csr_matrix
from sklearn.decomposition import TruncatedSVD
from sklearn.preprocessing import normalize
import faiss
from annoy import AnnoyIndex
import time

def get_embeddings(df_input):
    
    df_final = df_input.copy()

    print("1. Adım: Kullanıcı ve Oyun ID'leri kategorik indekslere dönüştürülüyor...")
    # ID'ler metin (string) olduğu için matris indeksine çevirmemiz gerekiyor
    df_final['user_code'] = df_final['user_id'].astype('category').cat.codes
    df_final['item_code'] = df_final['parent_asin'].astype('category').cat.codes

    # İleride geri dönüp hangi kodun hangi ID'ye ait olduğunu bulabilmek için sözlükler (mapping) oluşturalım
    user_mapping = dict(enumerate(df_final['user_id'].astype('category').cat.categories))
    item_mapping = dict(enumerate(df_final['parent_asin'].astype('category').cat.categories))
    # Ters eşleşme (ID girip kod almak için)
    item_to_code = {v: k for k, v in item_mapping.items()}

    print("2. Adım: Bellek dostu Sparse Matrix (CSR) oluşturuluyor...")
    # Seyrek matrisimizi inşa ediyoruz
    ratings = df_final['rating'].values
    user_codes = df_final['user_code'].values
    item_codes = df_final['item_code'].values

    # Satırlar: Oyunlar, Sütunlar: Kullanıcılar olacak şekilde kuruyoruz (Item-Based işbirlikçi filtreleme için)
    # Bu sayede oyunların benzerlik vektörlerini çıkaracağız
    item_user_matrix = csr_matrix((ratings, (item_codes, user_codes)), 
                                shape=(len(item_mapping), len(user_mapping)))

    print(f"Matris Yapısı: {item_user_matrix.shape} (Oyun Sayısı x Kullanıcı Sayısı)")

    print("\n3. Adım: TruncatedSVD ile Boyut Azaltma (Latent Factor Extraction)...")
    # 117 bin kullanıcılı devasa boyutu, oyunların gizli özelliklerini temsil eden 128 boyuta indiriyoruz. Ancak Toplam Varyans Oranı: %16.06'de kaldığı için optimize ediyoruz.
    # Standart KNN'in boyut lanetinden (curse of dimensionality) kaçış biletimiz budur!

    svd_final = TruncatedSVD(n_components=512, random_state=42)
    item_embeddings = svd_final.fit_transform(item_user_matrix)

    print(f"Final Oyun Vektörleri Boyutu: {item_embeddings.shape}")
    print(f"Açıklanan Toplam Varyans Oranı: %{svd_final.explained_variance_ratio_.sum() * 100:.2f}")
    
    return item_embeddings, item_to_code, item_mapping, df_final


def build_faiss_index(item_embeddings):
    """Vektörleri alır, normalize eder ve jet hızında KNN için FAISS indeksini kurar"""
    print("⚡ FAISS İndeksi inşa ediliyor...")
    
    # FAISS float32 veri tipiyle çok daha hızlı çalışır
    embeddings_f32 = item_embeddings.astype('float32')
    
    # 512 boyutlu vektörler için İç Çarpım (Inner Product - Kosinüs Benzerliği için) indeksi
    index_faiss = faiss.IndexFlatIP(512)
    
    # Kosinüs benzerliği hesaplayabilmek için vektörleri L2 normuna göre normalize ediyoruz
    faiss.normalize_L2(embeddings_f32)
    
    # Vektörleri arama motoruna yüklüyoruz
    index_faiss.add(embeddings_f32)
    
    print(f"✅ FAISS hazır! İndekslenen toplam oyun sayısı: {index_faiss.ntotal}")
    return index_faiss, embeddings_f32

def get_faiss_recommendations(target_asin, item_to_code, item_mapping, df_final, index_faiss, embeddings_f32, top_k=5):
    
    if target_asin not in item_to_code:
        print("Hata: Oyun bulunamadı!")
        return None
        
    target_code = item_to_code[target_asin]
    target_vector = embeddings_f32[target_code].reshape(1, -1)
    
    distances, indices = index_faiss.search(target_vector, top_k + 1) 
    
    game_title = df_final[df_final['parent_asin'] == target_asin]['title'].iloc[0]
    print(f"🎯 '{game_title}' İçin Öneriler:\n")
    
    recommendations = []
    for i in range(1, len(indices[0])):
        recommended_code = indices[0][i]
        recommended_asin = item_mapping[recommended_code]
        game_title = df_final[df_final['parent_asin'] == recommended_asin]['title'].iloc[0]
        print(f"{i}. {game_title} (Skor: {distances[0][i]:.4f})")
        recommendations.append(recommended_asin)
        
    return recommendations


def build_annoy_index(item_embeddings, n_trees=10):
    """Vektörleri alır ve Spotify'ın yaklaşıksal KNN kütüphanesi Annoy indeksini kurar"""
    print("🌲 Annoy İndeks ağaçları dikiliyor...")
    
    # 512 boyut ve kosinüs mesafesi (angular) tanımı
    index_annoy = AnnoyIndex(512, 'angular')
    
    # Tüm oyun vektörlerini sırasıyla Annoy'a ekliyoruz
    for item_code, vector in enumerate(item_embeddings):
        index_annoy.add_item(item_code, vector)
        
    # Ağaçları inşa ediyoruz (n_trees arttıkça doğruluk artar, hız milisaniye bazında düşer)
    index_annoy.build(n_trees)
    
    print(f"✅ Annoy hazır! İndekslenen toplam oyun sayısı: {index_annoy.get_n_items()}")
    return index_annoy

import time

def get_annoy_recommendations(target_asin, item_to_code, item_mapping, df_final, index_annoy, top_k=5):
    """Verilen oyun koduna göre Annoy kullanarak benzer oyunları/aksesuarları önerir"""
    
    # 1. Oyunun bizim matrisimizdeki indeks kodunu bulalım
    if target_asin not in item_to_code:
        print(f"Hata: {target_asin} kodlu ürün veri setinde bulunamadı!")
        return None
        
    target_code = item_to_code[target_asin]
    
    # 2. Annoy ile Yaklaşıksal KNN Araması (Hız Testi Başlıyor)
    start_time = time.time()
    # include_distances=True bize hem en yakın komşuların indekslerini hem de mesafelerini döner
    indices, distances = index_annoy.get_nns_by_item(target_code, top_k + 1, include_distances=True)
    end_time = time.time()
    
    search_duration = (end_time - start_time) * 1000 # Milisaniyeye çeviriyoruz
    print(f"🔍 Annoy Arama Süresi: {search_duration:.4f} milisaniye!\n")
    
    # Target ürünün adını ekrana basalım
    game_title = df_final[df_final['parent_asin'] == target_asin]['title'].iloc[0]
    print(f"🎯 [Annoy] '{game_title}' İçin Önerilen Ürünler:\n")
    print("-" * 60)
    
    recommendations = []
    # İlk sonuç ürünün kendisi olacağı için döngüyü 1'den başlatıyoruz
    for i in range(1, len(indices)):
        recommended_code = indices[i]
        recommended_asin = item_mapping[recommended_code]
        raw_distance = distances[i]
        
        # Ürünün adını ana verimizden çekelim
        recommended_title = df_final[df_final['parent_asin'] == recommended_asin]['title'].iloc[0]
        
        print(f"{i}. Ürün Adı: {recommended_title}")
        print(f"   Amazon Kodu: {recommended_asin}")
        print(f"   Mesafe Skoru (Düşük=Daha Benzer): {raw_distance:.4f}\n")
        
        recommendations.append(recommended_asin)
        
    return recommendations


import json
import pandas as pd

def parse_jsonl(path):
    """JSONL dosyasını satır satır açan jeneratör fonksiyonu"""
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip(): # Boş satırları atla
                yield json.loads(line)

def get_dataframe(path, max_rows=10000):
    """İlk aşamada test etmek için sadece belli bir satırı hızlıca okur"""
    i = 0
    df = {}
    for d in parse_jsonl(path):
        df[i] = d
        i += 1
        if i >= max_rows:
            break
    return pd.DataFrame.from_dict(df, orient='index')

def load_data():
    
    #! Öncelikle veri setlerini "Data" klasöründe yer alan "readme_data.txt" dosyasındaki linkler üzerinden indiriniz.

    # Dosya yollarını tanımlayalım 
    meta_path = "Data/raw/meta_Video_Games.jsonl"
    review_path = "Data/raw/Video_Games.jsonl"

    print("1. Adım: Meta verisi yükleniyor ve filtreleniyor...")
    # Meta verisindeki metinsel alanları (Content-Based öneri için) ve başlığı tutuyoruz
    meta_cols = ['parent_asin', 'title', 'categories', 'description']
    meta_list = []

    for row in parse_jsonl(meta_path):
        # Sadece ihtiyacımız olan sütunları çekerek hafif tutuyoruz
        filtered_row = {col: row.get(col, None) for col in meta_cols}
        meta_list.append(filtered_row)

    df_meta = pd.DataFrame(meta_list)
    # Tekrarlanan oyun kayıtları varsa temizleyelim
    df_meta = df_meta.drop_duplicates(subset=['parent_asin'])
    print(df_meta.shape) # Kaç benzersiz oyun olduğunu görelim

    print("\n2. Adım: Review verisi yükleniyor ve filtreleniyor...")
    # Collaborative Filtering ve zaman serisi analizi için gerekli sütunlar
    review_cols = ['user_id', 'parent_asin', 'rating', 'timestamp']
    review_list = []

    for row in parse_jsonl(review_path):
        filtered_row = {col: row.get(col, None) for col in review_cols}
        review_list.append(filtered_row)

    df_review = pd.DataFrame(review_list)
    print(df_review.shape) # Toplam kaç etkileşim/puanlama olduğunu görelim

    print("\n3. Adım: Veriler 'parent_asin' üzerinden birleştiriliyor...")
    # İki tabloyu inner join ile birleştiriyoruz (hem yorumu hem meta verisi olan oyunlar)
    df_merged = pd.merge(df_review, df_meta, on='parent_asin', how='inner')

    print(df_merged.columns)    
    
    return  df_merged

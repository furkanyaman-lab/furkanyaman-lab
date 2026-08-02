import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import seaborn as sns
from sklearn.decomposition import PCA

def K_means_clustering(X):
    wcss = []
    silhouette_scores = []
    k_range = range(2, 9) # 2 ile 8 arasındaki K değerlerini test ediyoruz

    for k in k_range:
        # random_state=42 vererek sonuçların her çalışmada tutarlı olmasını sağlıyoruz
        kmeans = KMeans(n_clusters=k, init='k-means++', random_state=42, n_init=10)
        kmeans.fit(X)
        
        wcss.append(kmeans.inertia_)
        
        # 100k veri büyük olabileceği için örneklem üzerinden Silhouette hesaplamak hız kazandırır
        # Eğer bilgisayarınız zorlanırsa sample_size=10000 yapabilirsiniz.
        score = silhouette_score(X, kmeans.labels_, sample_size=20000, random_state=42)
        silhouette_scores.append(score)

    # Grafikleri Çizdirme
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    # 1. Elbow Grafiği
    ax1.plot(k_range, wcss, 'bx-')
    ax1.set_title('Elbow Method (Dirsek Yöntemi)')
    ax1.set_xlabel('Küme Sayısı (K)')
    ax1.set_ylabel('WCSS (Inertia)')

    # 2. Silhouette Grafiği
    ax2.plot(k_range, silhouette_scores, 'rx-')
    ax2.set_title('Silhouette Scores (Siluet Skorları)')
    ax2.set_xlabel('Küme Sayısı (K)')
    ax2.set_ylabel('Silhouette Score')

    return plt.show()

def train_model(provider_df = "provider_df", X ="X", optimal_k = 4):
    
    # İdeal K sayısını seçip modeli eğitiyoruz
    kmeans_final = KMeans(n_clusters=optimal_k, init='k-means++', random_state=42, n_init=10)

    # Kümeleri tahmin et ve ana dataframe'e ekle
    provider_df['Cluster'] = kmeans_final.fit_predict(X)

    # Her noktanın tüm küme merkezlerine olan uzaklık matrisi
    transform_matrix = kmeans_final.transform(X)

    # Her doktorun SADECE ATANDIĞI küme merkezine olan Euclidean (Öklid) uzaklığını bulalım
    # Bu uzaklık bizim "Anomali Skorumuz" olacak. Merkezden ne kadar uzaksa, o kadar anormal!
    provider_df['Anomaly_Score'] = np.min(transform_matrix, axis=1)

    # En yüksek anomali skoruna sahip ilk %1'lik dilimi (Outlier threshold) belirleyelim
    threshold = np.percentile(provider_df['Anomaly_Score'], 99)
    provider_df['Is_Anomaly'] = provider_df['Anomaly_Score'] > threshold

    print(f"Model eğitildi! Toplam {provider_df['Is_Anomaly'].sum()} doktor anomali olarak işaretlendi.")
    
    # En yüksek anomali skoruna sahip ilk 5 doktoru listeleyelim
    top_anomalies = provider_df.sort_values(by='Anomaly_Score', ascending=False).head(5)

    # Orijinal temizlenmiş veri setinden bu doktorların isim ve branş bilgilerini çekip ekrana basalım
    for idx, row in top_anomalies.iterrows():
        print(f"\n--- ŞÜPHELİ PROVİDER (NPI: {int(row['National Provider Identifier'])}) ---")
        print(f"Branş: {row['Provider Type']} | Eyalet: {row['State Code of the Provider']}")
        print(f"Anomali Skoru: {row['Anomaly_Score']:.2f}")
        print(f"Fiyat Şişirme Oranı (Markup Ratio): {row['markup_ratio']:.2f} kat")
        print(f"Hasta Başına Mükerrer İşlem: {row['services_per_beneficiary']:.2f}")
        print(f"Günlük İşlem Yoğunluğu: {row['daily_service_intensity']:.2f}")
        
        # 1. PCA ile 6 boyuttan 2 boyuta indirgeme
    pca = PCA(n_components=2, random_state=42)
    X_pca = pca.fit_transform(X)

    # Görselleştirme için geçici bir DataFrame oluşturalım
    pca_df = pd.DataFrame(X_pca, columns=['PC1', 'PC2'])
    pca_df['Cluster'] = provider_df['Cluster'].astype(str)
    pca_df['Is_Anomaly'] = provider_df['Is_Anomaly']

    # 2. Grafik Çizimi
    plt.figure(figsize=(12, 8))

    # Önce normal noktaları soluk renklerle çizelim (Kümelerine göre)
    sns.scatterplot(
        data=pca_df[pca_df['Is_Anomaly'] == False], 
        x='PC1', y='PC2', 
        hue='Cluster', alpha=0.5, palette='Set2', legend='brief'
    )

    # Sonra anomalileri (Outliers) parlak kırmızı ve büyük çarpı (X) olarak üzerlerine basalım
    sns.scatterplot(
        data=pca_df[pca_df['Is_Anomaly'] == True], 
        x='PC1', y='PC2', 
        color='red', marker='X', s=100, label='Anomali (Outlier)'
    )

    plt.title('K-Means Kümeleme ve PCA ile Anomali Tespiti', fontsize=14)
    plt.xlabel(f'Ana Bileşen 1 (Açıklanan Varyans: {pca.explained_variance_ratio_[0]*100:.1f}%)')
    plt.ylabel(f'Ana Bileşen 2 (Açıklanan Varyans: {pca.explained_variance_ratio_[1]*100:.1f}%)')
    plt.legend(loc='upper right')
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.show()
    
    return kmeans_final








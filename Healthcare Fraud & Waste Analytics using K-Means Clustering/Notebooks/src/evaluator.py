# evaluator.py
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import silhouette_score

class KMeansAnomalyEvaluator:
    """
    K-Means tabanlı Sağlık Anomali Tespiti modelleri için 
    değerlendirme ve raporlama metrikleri sınıfı.
    """
    def __init__(self, model, X_scaled, df_original):
        self.model = model
        self.X = X_scaled
        self.df = df_original.copy()
        
    def calculate_cluster_metrics(self, sample_size=20000):
        """Küme kalitesini ölçen metrikleri hesaplar."""
        inertia = self.model.inertia_
        labels = self.model.labels_
        
        # Büyük verilerde hızlanmak için sample_size kullanılır
        sil_score = silhouette_score(self.X, labels, sample_size=sample_size, random_state=42)
        
        metrics = {
            "Inertia (WCSS)": inertia,
            "Silhouette Score": sil_score
        }
        return metrics

    def compute_anomaly_scores(self, percentile_threshold=99):
        """
        Her noktanın merkezine olan uzaklığını hesaplar ve 
        belirlenen yüzde dilimine göre anomalileri etiketler.
        """
        # Merkezlere olan uzaklık matrisi
        distances = self.model.transform(self.X)
        # Sadece ait olduğu küme merkezine olan en kısa uzaklık
        anomaly_scores = np.min(distances, axis=1)
        
        # Eşik değer belirleme (Örn: En yüksek uzaklığa sahip %1)
        threshold = np.percentile(anomaly_scores, percentile_threshold)
        is_anomaly = anomaly_scores > threshold
        
        self.df['Anomaly_Score'] = anomaly_scores
        self.df['Is_Anomaly'] = is_anomaly
        
        return self.df, threshold

    def generate_business_report(self, numeric_features):
        """
        Normal popülasyon ile Anomali popülasyonunu iş mantığına göre kıyaslar.
        Sağlık yöneticilerinin anlayacağı dilden rapor üretir.
        """
        if 'Is_Anomaly' not in self.df.columns:
            raise ValueError("Önce compute_anomaly_scores() fonksiyonunu çalıştırmalısınız.")
            
        # Anomali ve Normal grupların ortalamalarını kıyasla
        report = self.df.groupby('Is_Anomaly')[numeric_features].mean().T
        report.columns = ['Normal Sağlayıcılar', 'Anormal Sağlayıcılar (Şüpheli)']
        
        # Değişim miktarını kat bazında hesapla (Şüpheliler normallere göre kaç kat daha agresif?)
        report['Risk Faktörü (Katı)'] = report['Anormal Sağlayıcılar (Şüpheli)'] / report['Normal Sağlayıcılar']
        
        return report

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import classification_report, f1_score, confusion_matrix, roc_curve, auc

class ModelEvaluator:
    """
    Hukuk veri setleri ve dengesiz sınıf dağılımları için özelleştirilmiş 
    Model Değerlendirme (Evaluation) sınıfı.
    """
    def __init__(self, pipeline):
        """
        Parameters:
        -----------
        pipeline : sklearn.pipeline.Pipeline
            Eğitilmiş makine öğrenmesi pipeline modeli.
        """
        self.pipeline = pipeline

    def evaluate_with_threshold(self, X_test, y_test, threshold=0.24):
        """
        Belirli bir olasılık eşik değerine (Threshold) göre modeli test eder 
         ve detaylı performans raporunu ekrana basar.
        """
        # Sadece 0-1 tahmini değil, 1 olma olasılıklarını (probabilities) alıyoruz
        y_proba = self.pipeline.predict_proba(X_test)[:, 1]
        
        # Belirlenen eşik değerine göre nihai sınıfları ata
        y_pred = (y_proba >= threshold).astype(int)
        
        print(f"🎯 Uygulanan Olasılık Eşik Değeri (Threshold): {threshold:.2f}")
        print("--- Model Performans Raporu (Classification Report) ---")
        print(classification_report(y_test, y_pred, zero_division=0))
        
        return y_pred, y_proba

    def plot_confusion_matrix(self, y_test, y_pred, filename="confusion_matrix.png"):
        """
        Hata matrisini (Confusion Matrix) görselleştirir ve kaydeder.
        """
        cm = confusion_matrix(y_test, y_pred)
        plt.figure(figsize=(6, 5))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                    xticklabels=['Ret (0)', 'Kabul (1)'], 
                    yticklabels=['Ret (0)', 'Kabul (1)'])
        plt.ylabel('Gerçek Değerler')
        plt.xlabel('Model Tahminleri')
        plt.title('Hata Matrisi (Confusion Matrix)')
        plt.tight_layout()
        plt.savefig(filename)
        plt.close()
        print(f"💾 Hata matrisi grafiği '{filename}' olarak kaydedildi!")

    def plot_roc_curve(self, y_test, y_proba, filename="roc_curve.png"):
        """
        Modelin ayırt edicilik gücünü gösteren ROC Eğrisini çizer ve kaydeder.
        """
        fpr, tpr, _ = roc_curve(y_test, y_proba)
        roc_auc = auc(fpr, tpr)
        
        plt.figure(figsize=(6, 5))
        plt.plot(fpr, tpr, color='darkorange', lw=2, label=f'ROC Eğrisi (Alan = {roc_auc:.2f})')
        plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
        plt.xlim([0.0, 1.0])
        plt.ylim([0.0, 1.05])
        plt.xlabel('Yanlış Pozitif Oranı (False Positive Rate)')
        plt.ylabel('Doğru Pozitif Oranı (True Positive Rate)')
        plt.title('Receiver Operating Characteristic (ROC) Eğrisi')
        plt.legend(loc="lower right")
        plt.tight_layout()
        plt.savefig(filename)
        plt.close()
        print(f"💾 ROC Eğrisi grafiği '{filename}' olarak kaydedildi!")

    def analyze_errors_by_feature(self, X_test, y_test, y_pred, feature_name):
        """
        Hukuki Hata Analizi (Error Analysis):
        Modelin en çok hangi dilde veya hangi kantonda hata yaptığını kırılımlı gösterir.
        """
        analysis_df = pd.DataFrame({
            feature_name: X_test[feature_name],
            'Gerçek': y_test,
            'Tahmin': y_pred
        })
        
        # Sadece hatalı tahmin edilen satırları filtrele
        errors = analysis_df[analysis_df['Gerçek'] != analysis_df['Tahmin']]
        
        print(f"\n🔍 '{feature_name}' Sütununa Göre Hata Analizi Dağılımı:")
        error_counts = errors[feature_name].value_counts()
        print(error_counts)
        return error_counts

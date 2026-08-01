# src/evaluate.py
import torch
import pandas as pd
import numpy as np
import os
import pickle
from sklearn.metrics import classification_report, roc_auc_score, precision_recall_curve
from src.config import config
from src.dataset import load_kaggle_data, BloodCellDataset
from src.architectures import ConditionalVAE, vae_loss_fn

def evaluate_anomaly_detector():
    """
    22 parametreli dynamic_meta.pkl Hibrit Anomali Raporlama Motoru.
    """
    device = torch.device(config.DEVICE)
    print(f"\nHibrit (Reconstruction + Latent) Değerlendirme Başlatılıyor... Cihaz: {device}")
    
    # 1. Modelin Varlığını Kontrol Et ve Yükle
    model_path = os.path.join(config.MODEL_PRODUCTION_DIR, "best_cvae.pt")
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"[!] Üretim modeli bulunamadı: '{model_path}'. Lütfen önce modeli eğitin (Seçenek 1).")
        
    model = ConditionalVAE(
        feature_dim=len(config.FEATURES),
        num_classes=config.NUM_CLASSES,
        latent_dim=config.LATENT_DIM,
        hidden_dims=config.HIDDEN_DIMS
    ).to(device)
    
    model.load_state_dict(torch.load(model_path, map_location=device))
    model.eval()
    print("[+] En iyi C-VAE üretim modeli başarıyla yüklendi.")
    
    # 2. Veriyi ve dynamic_meta.pkl Dosyasını Yükle
    df = load_kaggle_data()
    
    # Test/Değerlendirme için Dataset sınıfını is_train=False ile kuruyoruz (dynamic_meta.pkl'ı okur)
    dataset = BloodCellDataset(df, is_train=False)
    
    # 3. Model Üzerinden Skorları Topla (Reconstruction Error Hesaplama)
    print("[+] Hücre profilleri latent uzaydan geçiriliyor, anomali skorları hesaplanıyor...")
    anomaly_scores = []
    
    with torch.no_grad():
        for i in range(len(dataset)):
            x, c_onehot, _ = dataset[i]
            
            # Batch boyutunu simüle et (1, feature_dim)
            x_batch = x.unsqueeze(0).to(device)
            c_batch = c_onehot.unsqueeze(0).to(device)
            
            # Modeli besle
            x_recon, mu, logvar = model(x_batch, c_batch)
            
            # Saf Rekonstrüksiyon Hatası (Mean Squared Error) anomali skoru olarak iş görür
            recon_error = torch.mean((x_batch - x_recon) ** 2).item()
            anomaly_scores.append(recon_error)
            
    anomaly_scores = np.array(anomaly_scores)
    
    # 4. Binary Anomali Etiketlerini Belirle (Sınıf 0 = Sağlıklı, Diğerleri = Anomali)
    # Gerçek etiketler: 0 ise Normal (0), 1-2-3 ise Anormal (1)
    binary_true_labels = np.where(df['anomaly_label'].values == 0, 0, 1)
    
    # 5. Eşik Değeri (Threshold) Optimizasyonu
    # Precision-Recall eğrisini kullanarak F1-Skorunu maksimize eden en iyi eşik değerini buluyoruz
    precisions, recalls, thresholds = precision_recall_curve(binary_true_labels, anomaly_scores)
    
    # Sıfıra bölünme riskine karşı küçük bir eps ekleyerek F1 hesapla
    f1_scores = (2 * precisions * recalls) / (precisions + recalls + 1e-8)
    best_idx = np.argmax(f1_scores)
    best_threshold = thresholds[best_idx] if best_idx < len(thresholds) else thresholds[-1]
    
    # Tahminleri oluştur
    binary_predictions = np.where(anomaly_scores >= best_threshold, 1, 0)
    
    # 6. Grafiksiz Raporlama Ekranı
    print("\n" + "="*60)
    print("         ANOMALİ DETEKTÖRÜ PERFORMANS RAPORU (C-VAE)       ")
    print("="*60)
    print(f"[*] Optimize Edilmiş Anomali Eşik Değeri: {best_threshold:.6f}")
    
    try:
        auc_score = roc_auc_score(binary_true_labels, anomaly_scores)
        print(f"[*] ROC-AUC Skoru: {auc_score:.4f}")
    except Exception:
        print("[!] ROC-AUC hesaplanamadı (Tek bir sınıf baskın olabilir).")
        
    print("\n[+] Sınıflandırma Detayları (0: Sağlıklı Profil, 1: Patolojik Anomali):")
    print("-"*60)
    print(classification_report(binary_true_labels, binary_predictions, target_names=["Sağlıklı", "Anomalili"]))
    print("="*60)
    
if __name__ == "__main__":
    evaluate_anomaly_detector()
# src/inference.py
import torch
import pandas as pd
import numpy as np
import os
import pickle
from src.config import config
from src.architectures import ConditionalVAE

class BloodCellGenerator:
    def __init__(self):
        self.device = torch.device(config.DEVICE)
        # NOT: Başlatıcıda sabit bir model yüklemiyoruz. 
        # Model, target_class seçildiği an dinamik olarak hafızaya alınacak.

    def generate_synthetic_data(self, target_class: int, num_samples: int = 5) -> pd.DataFrame:
        """ Gelen talebe göre doğru uzman modeli (1, 2 veya 3) dinamik olarak ayağa kaldırır """
        
        # Eğer sağlıklı profil (0) istenirse, mantıksal olarak Uzman 1'in sağlıklı modunu kullanabiliriz
        if target_class == 0:
            expert_id = 1
            inner_class = 0  # Uzman model için 0 = Sağlıklı
        else:
            expert_id = target_class
            inner_class = 1  # Uzman model için 1 = İlgili Patoloji
            
        # Dinamik Dosya Yolları
        model_path = os.path.join(config.MODEL_PRODUCTION_DIR, f"expert_cvae_{expert_id}.pt")
        meta_path = os.path.join(config.PROCESSED_DATA_DIR, f"expert_meta_1.pkl")
        
        # Emniyet Kilitleri Kontrolü
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"[!] İlgili uzman model dosyası bulunamadı: '{model_path}'. Lütfen önce eğitimi çalıştırın.")
        if not os.path.exists(meta_path):
            raise FileNotFoundError(f"[!] Normalizasyon sınır pkl dosyası bulunamadı: '{meta_path}'.")
            
        # 1. Doğru Uzman Modeli Hafızada İnşa Et
        model = ConditionalVAE(
            feature_dim=len(config.FEATURES),
            num_classes=config.NUM_CLASSES, # Her uzman artık 2 sınıflı (Sağlıklı vs Patoloji)
            latent_dim=config.LATENT_DIM,
            hidden_dims=config.HIDDEN_DIMS
        ).to(self.device)
        
        # Ağırlıkları yükle
        model.load_state_dict(torch.load(model_path, map_location=self.device))
        model.eval()
        
        # Metadata sınır değerlerini yükle
        with open(meta_path, "rb") as f:
            meta_ranges = pickle.load(f)
            
        generated_profiles = []
        
        # 2. Üretim (Inference) Döngüsü
        with torch.no_grad():
            for _ in range(num_samples):
                # Çeşitlilik için latent gürültü örneklemesi
                z = torch.randn(1, config.LATENT_DIM).to(self.device)
                
                # Koşul enjeksiyonu için One-Hot Vektör
                c_onehot = torch.zeros(1, config.NUM_CLASSES).to(self.device)
                c_onehot[0, inner_class] = 1.0
                
                # Katman bazlı enjeksiyonlu Decoder'dan geçir
                sample_scaled = model.decode(z, c_onehot).cpu().numpy()[0]
                generated_profiles.append(sample_scaled)
                
        # 3. De-Normalizasyon Paneli
        df_scaled = pd.DataFrame(generated_profiles, columns=config.FEATURES)
        df_rescaled = pd.DataFrame()
        
        # Ölçeklenmiş veriyi gerçek tıbbi aralığına geri çek (EMNİYET KİLİDİ)
        for col in config.FEATURES:
            f_min = meta_ranges[col]["min"]
            f_max = meta_ranges[col]["max"]
            
            df_rescaled[col] = df_scaled[col] * (f_max - f_min) + f_min
            
            #  Tıbbi ve fiziksel tüm değerleri 0'a clip'le (Negatif olamaz)
            df_rescaled[col] = df_rescaled[col].clip(lower=0.0)
            
            #  Yüzdesel alanlar %100'ü geçemez
            if col in ["nucleus_area_pct", "cytoplasm_ratio", "hematocrit_pct"]:
                df_rescaled[col] = df_rescaled[col].clip(upper=100.0)
                
        # Orijinal global etiket kimliğini ekle
        df_rescaled['predicted_condition'] = target_class
        return df_rescaled
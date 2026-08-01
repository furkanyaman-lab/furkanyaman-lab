# src/diagnose.py
import torch
import os
import pandas as pd
import numpy as np
from src.config import config
from src.architectures import ConditionalVAE, vae_loss_fn
import pickle

class BloodDiagnoser:
    def __init__(self):
        self.device = torch.device(config.DEVICE)
        self.experts = {}
        self.meta_ranges = None
        self._load_all_experts()

    def _load_all_experts(self):
        # Ortak metadata dosyasını yükle
        meta_path = os.path.join(config.PROCESSED_DATA_DIR, "expert_meta_1.pkl")
        with open(meta_path, 'rb') as f:
            self.meta_ranges = pickle.load(f)

        # 4 Modeli de hafızaya yükle (0: Sağlıklı, 1: Enfeksiyon, 2: Lösemi, 3: Trombositopeni)
        expert_names = {
            0: "Sağlıklı / Normal Profil",
            1: "Akut Enfeksiyon Riski",
            2: "Lösemi Patolojisi Profil",
            3: "Trombositopeni (Düşük Trombosit)"
        }

        for idx, name in expert_names.items():
            model = ConditionalVAE(
                feature_dim=len(config.FEATURES),
                num_classes=config.NUM_CLASSES,
                latent_dim=config.LATENT_DIM,
                hidden_dims=config.HIDDEN_DIMS
            ).to(self.device)
            
            # Eğer sınıf 0 ise (sağlıklı), uzman 1 modelinin ana ağırlıklarından veya kaydedilen modelden besle
            model_file = f"expert_cvae_{idx if idx != 0 else 1}.pt"
            model_path = os.path.join(config.MODEL_PRODUCTION_DIR, model_file)
            
            if os.path.exists(model_path):
                model.load_state_dict(torch.load(model_path, map_location=self.device))
                model.eval()
                self.experts[idx] = {"model": model, "name": name}
            else:
                print(f"[!] Uyarı: {name} için model dosyası bulunamadı!")

    def predict(self, raw_patient_data: dict):
        """
        Gelen ham hasta sözlüğünü normalize eder, tüm uzmanlardan geçirir,
        katsayı ölçeklemesi yapar ve TIBBİ GÜVENLİK KAPISI (Gated Logic) ile 
        sapmaları sıfırlayarak nihai teşhisi koyar.
        """
        # 1. Ham Kritik Değerleri Filtre İçin Çekiyoruz
        wbc = raw_patient_data.get("wbc_count_per_ul", 7000.0)
        plt = raw_patient_data.get("platelet_count_per_ul", 250000.0)
        circularity = raw_patient_data.get("circularity", 0.85)
        
        # 2. Normalizasyon Alanı
        scaled_features = []
        for col in config.FEATURES:
            f_min = self.meta_ranges[col]["min"]
            f_max = self.meta_ranges[col]["max"]
            default_val = (f_min + f_max) / 2.0
            
            val = raw_patient_data.get(col, default_val)
            denom = f_max - f_min if (f_max - f_min) > 0 else 1e-8
            scaled_val = (val - f_min) / denom
            scaled_features.append(np.clip(scaled_val, 0.0, 1.0))

        x_tensor = torch.tensor([scaled_features], dtype=torch.float32).to(self.device)
        
        LOSS_SCALES = {0: 1.0, 1: 0.5, 2: 0.4, 3: 3.5}
        raw_losses = {}  
        scaled_losses = {}
        
        # 3. Tüm uzmanları yarıştır
        with torch.no_grad():
            for idx, expert in self.experts.items():
                c_vector = np.zeros(2, dtype=np.float32)
                if idx == 0:
                    c_vector[0] = 1.0
                else:
                    c_vector[1] = 1.0
                
                c_tensor = torch.tensor([c_vector], dtype=torch.float32).to(self.device)
                x_recon, _, _ = expert["model"](x_tensor, c_tensor)
                
                # Ham hatayı hesapla ve kaydet
                rec_loss = torch.mean((x_recon - x_tensor) ** 2).item()
                raw_losses[idx] = rec_loss  # <-- Buraya ekledik 🎯
                
                # Ölçeklenmiş adil hatayı hesapla ve kaydet
                scaled_losses[idx] = rec_loss * LOSS_SCALES.get(idx, 1.0)

        # 4. Yapay Zekânın İlk Ham Kararı
        ai_decision = min(scaled_losses, key=scaled_losses.get)
        final_decision = ai_decision

        # ======================================================================================
        # 🩺 TIBBİ GÜVENLİK KAPISI (GATED LOGIC) -> Tıbbi koşullar ekleyerek doğruluğu artırmak
        # ======================================================================================
        
        # KURAL 1: Trombositopeni Çelişkisi Engelleme
        if ai_decision == 3 and plt > 180000.0:
            sorted_alternatives = sorted(scaled_losses, key=scaled_losses.get)
            final_decision = sorted_alternatives[1] if sorted_alternatives[1] != 3 else sorted_alternatives[2]

        # KURAL 2: Enfeksiyon ve Lösemi Ayrımı Sınırı
        if final_decision == 2 and wbc < 10500.0:
            if wbc > 8500.0:
                final_decision = 1
            else:
                final_decision = 0

        # KURAL 3: Sağlıklı Profil
        if final_decision == 2 and wbc < 8500.0 and plt > 200000.0 and circularity > 0.80:
            final_decision = 0
            
        # KURAL 4: Gerçek Trombositopeni Koruması
        if plt < 165000.0:
            final_decision = 3

        # =========================================
        # 📊 MODEL TANI RAPORU (TERMINAL ÇIKTISI)
        # =========================================
        print("\n" + "="*65)
        print(" 🩸 MODEL TANI VE HİBRİT KLİNİK RAPORU")
        print("="*65)
        print(f"🔬 Gelen Kan Değerleri Analiz Edildi...")
        print(f"   [Girdiler] -> WBC: {wbc:.1f} /uL | PLT: {plt:.1f} /uL | Çap: {circularity:.2f}")
        print("-"*65)
        
        for idx, r_loss in raw_losses.items():
            s_loss = scaled_losses[idx]
            expert_name = self.experts[idx]['name']
            print(f" -> {expert_name:<20} | Ham Hata: {r_loss:.6f} | Ölçekli Hata: {s_loss:.6f}")
            
        print("-"*65)
        
        ai_name = self.experts[ai_decision]['name'].upper()
        final_name = self.experts[final_decision]['name'].upper()
        
        print(f"🤖 Moodel İlk Tercih    : {ai_name}")
        print(f"🩺 Tıbbi Geçit (Gated Logic): {'ONAYLANDI ✓' if ai_decision == final_decision else 'DÜZELTİLDİ ⚠'}")
        print("-"*65)
        print(f"🏆 NİHAİ KLİNİK TEŞHİS     : {final_name}")
        
        final_confidence = max(0.0, min(100.0, 100.0 - (scaled_losses[final_decision] * 1000)))
        print(f"🎯 SİSTEM GÜVEN SKORU      : %{final_confidence:.2f}")
        print("="*65 + "\n")

        return final_decision
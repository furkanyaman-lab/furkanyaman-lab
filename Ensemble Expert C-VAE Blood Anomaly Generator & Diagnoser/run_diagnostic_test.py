# run_diagnostic_test.py
import torch
import numpy as np
import pandas as pd
import os
import pickle
from src.config import config
from src.architectures import ConditionalVAE
from src.diagnose import BloodDiagnoser

def generate_profiles_for_expert(expert_id, num_samples=5):
    """Belirli bir uzman modelden ham ölçekte yapay veri üretir."""
    device = torch.device(config.DEVICE)
    
    model = ConditionalVAE(
        feature_dim=len(config.FEATURES),
        num_classes=config.NUM_CLASSES,
        latent_dim=config.LATENT_DIM,
        hidden_dims=config.HIDDEN_DIMS
    ).to(device)
    
    model_file = f"expert_cvae_{expert_id if expert_id != 0 else 1}.pt"
    model_path = os.path.join(config.MODEL_PRODUCTION_DIR, model_file)
    meta_path = os.path.join(config.PROCESSED_DATA_DIR, "expert_meta_1.pkl")
    
    if not os.path.exists(model_path):
        return []
        
    model.load_state_dict(torch.load(model_path, map_location=device))
    model.eval()
    
    with open(meta_path, 'rb') as f:
        meta_ranges = pickle.load(f)
        
    z = torch.randn(num_samples, config.LATENT_DIM).to(device)
    c_vector = np.zeros(2, dtype=np.float32)
    if expert_id == 0:
        c_vector[0] = 1.0  # Sağlıklı
    else:
        c_vector[1] = 1.0
    c_array = np.array([c_vector] * num_samples, dtype=np.float32)
    c = torch.from_numpy(c_array).to(device)
    
    with torch.no_grad():
        generated_scaled = model.decode(z, c).cpu().numpy()
        
    profiles = []
    for i in range(num_samples):
        patient_dict = {}
        for j, col in enumerate(config.FEATURES):
            f_min = meta_ranges[col]["min"]
            f_max = meta_ranges[col]["max"]
            rescaled_val = generated_scaled[i, j] * (f_max - f_min) + f_min
            
            rescaled_val = max(0.0, rescaled_val)
            if col in ["nucleus_area_pct", "circularity", "hematocrit_pct"]:
                rescaled_val = min(100.0 if col != "circularity" else 1.0, rescaled_val)
                
            patient_dict[col] = rescaled_val
        profiles.append(patient_dict)
        
    return profiles

def run_diagnostic_simulation():
    """Main.py üzerinden çağrılacak ana simülasyon fonksiyonu"""
    print("\n[...] Teşhis motoru başlatılıyor, uzman modeller yükleniyor...")
    diagnoser = BloodDiagnoser()
    
    expert_mapping = {
        0: "Sağlıklı Baseline",
        1: "Akut Enfeksiyon",
        2: "Lösemi Patolojisi",
        3: "Trombositopeni"
    }
    
    results_table = []
    print("\n[+] 4 Farklı gruptan 5'er profil üretiliyor ve teşhise gönderiliyor...\n")
    
    for true_class_id, class_name in expert_mapping.items():
        samples = generate_profiles_for_expert(true_class_id, num_samples=5)
        
        for idx, sample in enumerate(samples):
            # Teşhis motoruna kör test (blind test) yapılıyor
            predicted_class_id = diagnoser.predict(sample)
            
            results_table.append({
                "ID": f"Sınıf_{true_class_id}_#{idx+1}",
                "Üreten Uzman (Gerçek)": class_name,
                "WBC (/uL)": f"{sample['wbc_count_per_ul']:.1f}",
                "PLT (/uL)": f"{sample['platelet_count_per_ul']:.1f}",
                "Çap (um)": f"{sample['cell_diameter_um']:.2f}",
                "Tahmin Edilen Teşhis": expert_mapping[predicted_class_id],
                "Durum": "✅ DOĞRU" if true_class_id == predicted_class_id else "❌ SAPMA"
            })
            
    df_results = pd.DataFrame(results_table)
    
    print("\n" + "="*95)
    print(" 🏁 ENSEMBLE C-VAE BÖLÜMLENMİŞ TEŞHİS MOTORU KÖR TEST SONUÇLARI")
    print("="*95)
    print(df_results.to_string(index=False, justify='center'))
    print("="*95 + "\n")

if __name__ == "__main__":
    run_diagnostic_simulation()
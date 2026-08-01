# main.py
import os
import sys
import pandas as pd
from src.config import config
from src.train import train_all_experts
from src.inference import BloodCellGenerator
from run_diagnostic_test import *

CLASS_MAPPING = {
    0: "Sağlıklı / Normal Kan Profili",
    1: "Akut Enfeksiyon Riski (Hypersegmented)",
    2: "Lösemi Patolojisi (Leukemia Profile)",
    3: "Trombositopeni (Kritik Düşük Trombosit)"
}

def display_main_menu():
    print("\n" + "="*60)
    print("   ENSEMBLE EXPERT C-VAE KLİNİK PANEL")
    print("="*60)
    print(" [1] -> 3 Farklı Uzman Modeli Sıfırdan Eğit (Train)")
    print(" [2] -> 22 Parametreli Eksiksiz Hasta Profili Üret (Generate)")
    print(" [3] -> Yapay Teşhis Motorunu Test Et (Kör Test)")
    print(" [4] -> Sistemden Çıkış (Exit)")
    print("="*60)

def handle_generation():
    print("\n------------------------------------------------------------")
    print(f"{'Sınıf ID':<12} | {'Hedef Anomali / Hastalık Profili':<40}")
    print("------------------------------------------------------------")
    for class_id, disease_name in CLASS_MAPPING.items():
        print(f" [{class_id}]        | {disease_name}")
    print("------------------------------------------------------------")
    
    while True:
        try:
            class_id_input = input("-> Üretilecek profilin Sınıf ID'sini girin: ").strip()
            target_class = int(class_id_input)
            if target_class in CLASS_MAPPING:
                break
            print(f"[!] Geçersiz ID. Seçenekler: {list(CLASS_MAPPING.keys())}")
        except ValueError:
            print("[!] Lütfen geçerli bir tam sayı giriniz.")
            
    # Döngü içinde num_samples değişkenini koruyoruz
    while True:
        try:
            samples_input = input("-> Kaç adet tıbbi profil üretilsin?: ").strip()
            num_samples = int(samples_input)
            if num_samples > 0:
                break
            print("[!] Lütfen 0'dan büyük bir değer giriniz.")
        except ValueError:
            print("[!] Lütfen geçerli bir sayı giriniz.")
            
    print(f"\n--- UZMAN GENERATOR TETİKLENDİ: {CLASS_MAPPING[target_class]} ---")
    
    try:
        generator = BloodCellGenerator()
        df = generator.generate_synthetic_data(target_class=target_class, num_samples=num_samples)
        
        print("\n" + "="*50)
        print(f"   ÜRETİLEN YAPAY KLİNİK PROFİLLER (Sınıf: {target_class})")
        print("\n" + "="*50)
        
        # O meşhur, dikey sıralı klinisyen paneli gösterimi
        for i in range(len(df)):
            row = df.iloc[i]
            print(f"\n[KLİNİK NUMUNE #{i+1}]")
            print("-" * 45)
            print(f" Morfoloji: Çap: {row['cell_diameter_um']:.2f} um | Çekirdek Alanı: {row['nucleus_area_pct']:.1f}% | Dairesellik: {row['circularity']:.2f}")
            print(f" Optik     : R/G/B Oranları: {row['mean_r']:.1f}/{row['mean_g']:.1f}/{row['mean_b']:.1f} | Boyanma Şiddeti: {row['stain_intensity']:.2f}")
            print(f" CBC Paneli: WBC (Lökosit)  : {row['wbc_count_per_ul']:.1f} /uL")
            print(f"             RBC (Eritrosit) : {row['rbc_count_millions_per_ul']:.2f} M/uL")
            print(f"             Hemoglobin      : {row['hemoglobin_g_dl']:.1f} g/dL")
            print(f"             Hematokrit      : {row['hematocrit_pct']:.1f}%")
            print(f"             PLATELET (Trombosit): {row['platelet_count_per_ul']:.1f} /uL")
            print(f"             MCV / MCHC      : {row['mcv_fl']:.1f} fL / {row['mchc_g_dl']:.1f} g/dL")
            print("-" * 45)
            
        df.to_csv("expert_synthetic_profiles.csv", index=False)
        print("\n[+] Profil verileri 'expert_synthetic_profiles.csv' olarak ana dizine başarıyla kaydedildi.")
    except Exception as e:
        print(f"\n[!] Üretim esnasında kritik bir hata oluştu: {e}")

def handle_diagnostic_test():
    """Yeni eklenen Bayesyen Teşhis Motorunu alt süreç olarak tetikler."""
    import subprocess
    import sys
    
    print("\n" + "-"*60)
    print("[...] Teşhis motoru başlatılıyor, uzman modeller yükleniyor...")
    print("-"*60)
    
    # main.py'nin olduğu klasördeki run_diagnostic_test.py'nin tam mutlak yolunu buluyoruz
    current_dir = os.path.dirname(os.path.abspath(__file__))
    target_script = os.path.join(current_dir, "run_diagnostic_test.py")
    
    if not os.path.exists(target_script):
        print(f"[!] Hata: '{target_script}' konumunda dosya bulunamadı!")
        print("[!] Lütfen run_diagnostic_test.py dosyasının main.py ile aynı klasörde olduğundan emin olun.")
        return

    try:
        # Mevcut python executable'ını kullanarak scripti terminalden çağırır gibi tetikliyoruz
        result = subprocess.run([sys.executable, target_script], check=True)
    except subprocess.CalledProcessError as e:
        print(f"[!] Test scripti çalışırken bir hata kodu döndürdü: {e}")
    except Exception as e:
        print(f"[!] Test sırasında beklenmeyen bir hata oluştu: {e}")

def main():
    while True:
        display_main_menu()
        choice = input("-> Yapmak istediğiniz işlem (1-4): ").strip()
        if choice == '1':
            import shutil
            if os.path.exists(config.PROCESSED_DATA_DIR):
                shutil.rmtree(config.PROCESSED_DATA_DIR)
            train_all_experts()
        elif choice == '2':
            handle_generation()
        elif choice == '3':
            handle_diagnostic_test()
        elif choice == '4':
            print("[+] Panel kapatılıyor. İyi çalışmalar !")
            sys.exit(0)
        else:
            print("[!] Geçersiz seçim. Lütfen 1, 2, 3 veya 4 girin.")

if __name__ == "__main__":
    main()
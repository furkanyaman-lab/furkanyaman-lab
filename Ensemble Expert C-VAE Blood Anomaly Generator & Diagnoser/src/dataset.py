# src/dataset.py
import torch
import pandas as pd
import numpy as np
import os
import pickle
from torch.utils.data import Dataset, DataLoader
from src.config import config
import kagglehub
import shutil

def load_kaggle_data() -> pd.DataFrame:
    
    path = os.path.join("Data", "raw")
    os.makedirs(path, exist_ok=True)
    
    gecici_yol = kagglehub.dataset_download("alitaqishah/blood-cell-anomaly-detection-2025") # Verinin kaggle kimliği
    
    for dosya_adi in os.listdir(gecici_yol):
        kaynak_dosya = os.path.join(gecici_yol, dosya_adi)
        hedef_dosya = os.path.join(path, dosya_adi)
        
        if os.path.isdir(kaynak_dosya):
            if os.path.exists(hedef_dosya):
                shutil.rmtree(hedef_dosya)
            shutil.copytree(kaynak_dosya, hedef_dosya)
        else:
            shutil.copy(kaynak_dosya, hedef_dosya)
            
    print(f"✅ Tüm veri seti başarıyla buraya kopyalandı: {path}")
    
    projedeki_dosyalar = os.listdir(path)
    csv_dosyalari = [f for f in projedeki_dosyalar if f.endswith(".csv")]
    
    if csv_dosyalari:

        hedef_csv_yolu = os.path.join(path, csv_dosyalari[0])
        
        df = pd.read_csv(hedef_csv_yolu, low_memory=False)
        print(f"📊 Veri yerel klasörden başarıyla yüklendi! Satır sayısı: {len(df)}")
        return df 
    else:
        print("⚠️ Klasörde CSV dosyası bulunamadı. İçerideki dosyalar:", projedeki_dosyalar)
        return None
    

class ExpertDataset(Dataset):
    """Bu sınıfın temel amacı, ham veri setini belirli bir anomali türünü tespit etmek üzere ikili sınıflandırma (binary classification) modeline hazır hale getirmektir."""
    def __init__(self, df: pd.DataFrame, target_anomaly: int, is_train: bool = True):
        self.features = config.FEATURES
        
        # Sadece Sağlıklı (0) ve İlgili Anomali (target_anomaly) verilerini filtrele
        self.df = df[df['anomaly_label'].isin([0, target_anomaly])].copy()
        
        # İkili Sınıflandırma Etiketi Yap: Sağlıklı -> 0, Anomali -> 1
        self.labels = np.where(self.df['anomaly_label'].values == 0, 0, 1)
        
        meta_path = os.path.join(config.PROCESSED_DATA_DIR, f"expert_meta_{target_anomaly}.pkl")
        
        if is_train: # (Eğitim modu için): Seçilen özelliklerin (features) minimum ve maksimum değerlerini hesaplar ve bir sözlük (dictionary) olarak pickle formatında kaydeder.
            meta_ranges = {}
            for col in self.features:
                meta_ranges[col] = {"min": float(self.df[col].min()), "max": float(self.df[col].max())}
            os.makedirs(config.PROCESSED_DATA_DIR, exist_ok=True)
            with open(meta_path, "wb") as f:
                pickle.dump(meta_ranges, f)
            self.meta_ranges = meta_ranges
        else: # (Test/Validation modu için): Daha önce eğitimde kaydedilen min-max değerlerini yükler. Bu, modelin test verisinde eğitim verisindeki ölçeği kullanmasını sağlar.
            if os.path.exists(meta_path):
                with open(meta_path, "rb") as f:
                    self.meta_ranges = pickle.load(f)
            else:
                self.meta_ranges = {col: {"min": float(self.df[col].min()), "max": float(self.df[col].max())} for col in self.features}

        # On-the-fly [0, 1] Kırpılmış Normalizasyon. Veriyi 0 ila 1 arasına sıkıştırdık (Normalize ettik)
        for col in self.features:
            f_min = self.meta_ranges[col]["min"]
            f_max = self.meta_ranges[col]["max"]
            denom = f_max - f_min if (f_max - f_min) > 0 else 1e-8
            self.df[col] = (self.df[col] - f_min) / denom
            self.df[col] = np.clip(self.df[col], 0.0, 1.0)

    def __len__(self):
        return len(self.df)

    def __getitem__(self, idx): # Modelimizde hem One-Hot etiketler, hem de normal tam sayı etiketler bulunduğu için bu fonksiyonu oluşturduk
        x = torch.tensor(self.df.iloc[idx][self.features].values.astype(np.float32), dtype=torch.float32)
        y_label = self.labels[idx]
        
        c_onehot = torch.zeros(config.NUM_CLASSES)
        c_onehot[y_label] = 1.0
        return x, c_onehot, y_label


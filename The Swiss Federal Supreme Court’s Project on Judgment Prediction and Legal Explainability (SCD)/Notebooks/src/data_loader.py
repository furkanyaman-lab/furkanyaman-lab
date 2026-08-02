import os
import shutil
import kagglehub
import pandas as pd

def load_data():
    path = os.path.join("Data", "raw")
    os.makedirs(path, exist_ok=True)
    
    gecici_yol = kagglehub.dataset_download("mahdavi1202/swiss-federal-supreme-court-dataset-scd")
    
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


from sklearn.preprocessing import StandardScaler
import pandas as pd
import numpy as np

def clean_data(df):
    
    cdf = df.copy()
        
        # 1. Tamamen gereksiz sütunları kaldırın
    """index (Zaten satır numarası)

    Middle Initial of the Provider (İkinci ad baş harfi, gereksiz)

    Street Address 1 of the Provider / Street Address 2 of the Provider (Sokak detayına ihtiyacımız yok)

    Zip Code of the Provider (Posta kodu çok spesifik ve gürültü yaratır)

    Country Code of the Provider (Zaten neredeyse tamamı US - Amerika'dır)"""

    dropped_cols = [
        'index', 'Middle Initial of the Provider', 
        'Street Address 1 of the Provider', 'Street Address 2 of the Provider', 
        'Zip Code of the Provider', 'Country Code of the Provider'
    ]
    df_cleaned = cdf.drop(columns=dropped_cols)
    
    return df_cleaned

# Doğru özellik mühendisliği için NaN verileri aşağıdaki fonksiyonda düzenledik.

def type_conversion(df_input):

    df = df_input.copy()

    # 1. Metinsel eksik verileri dolduralım
    df['First Name of the Provider'] = df['First Name of the Provider'].fillna('Unknown')
    df['Credentials of the Provider'] = df['Credentials of the Provider'].fillna('Unknown')
    df['Gender of the Provider'] = df['Gender of the Provider'].fillna('Unknown')

    # 2. Sayısal olması gereken sütunları listeyelim
    numeric_cols = [
        'Number of Services', 
        'Number of Medicare Beneficiaries',
        'Number of Distinct Medicare Beneficiary/Per Day Services',
        'Average Medicare Allowed Amount', 
        'Average Submitted Charge Amount',
        'Average Medicare Payment Amount',
        'Average Medicare Standardized Amount'
    ]

    # 3. Bu sütunlardaki olası virgül/boşluk karakterlerini temizleyip float tipine dönüştürelim
    for col in numeric_cols:
        # Eğer veri zaten string ise temizlik yap, yoksa hata vermemesi için kontrol et
        df[col] = df[col].astype(str).str.replace(',', '').str.strip()
        # Sayıya dönüştürülemeyen hatalı karakterler varsa onları NaN yap
        df[col] = pd.to_numeric(df[col], errors='coerce')

    # 4. Sayısala dönerken NaN oluşan yerler var mı kontrol edelim ve buraları dolduralım
    # CMS verisinde sayısal alan boşsa, o branşın (Provider Type) o sütundaki ortalamasını basmak en mantıklısıdır.
    for col in numeric_cols:
        if df[col].isnull().sum() > 0:
            df[col] = df[col].fillna(df.groupby('Provider Type')[col].transform('mean'))
            # Eğer hala NaN kaldıysa (o branşın tamamı boşsa), genel ortalamayı bas
            df[col] = df[col].fillna(df[col].mean())
            
    return df

def create_features(df_input):
    
    df = df_input.copy()
    
    # A. Fiyat Şişirme Oranı (Markup Ratio)
    # Doktor yasal sınırın kaç katı fiyat talep etmiş?
    df['markup_ratio'] = df['Average Submitted Charge Amount'] / (df['Average Medicare Allowed Amount'] + 0.001)

    # B. Hizmet Başına Benzersiz Hasta Oranı
    # Bir hastaya durmadan aynı işlemi mi tekrarlamış (Overutilization)?
    # Bu oran 1'e yakınsa her hizmet farklı hastaya, çok yüksekse aynı hastaya mükerrer işlem yapılmıştır.
    df['services_per_beneficiary'] = df['Number of Services'] / (df['Number of Medicare Beneficiaries'] + 0.001)

    # C. Günlük Hizmet Yoğunluğu
    # Doktorun gün başına düşen benzersiz hizmet sayısı. Aşırı yüksek olması zaman/operasyon anomalisidir.
    df['daily_service_intensity'] = df['Number of Services'] / (df['Number of Distinct Medicare Beneficiary/Per Day Services'] + 0.001)

    # D. Devlet Reddetme / Kesinti Oranı
    # Talep edilen paranın yüzde kaçı devlet tarafından reddedilmiş veya kesilmiş?
    df['deduction_rate'] = (df['Average Submitted Charge Amount'] - df['Average Medicare Payment Amount']) / (df['Average Submitted Charge Amount'] + 0.001)
    
    return df

def provider_df_scaled(df_input):
    
    df = df_input.copy()
    # Doktor bazında özet veri setini oluşturalım
    provider_df = df.groupby(['National Provider Identifier', 'Provider Type', 'State Code of the Provider', 'Gender of the Provider']).agg({
        'Number of Services': 'sum',                          # Toplam yaptığı işlem sayısı
        'Average Submitted Charge Amount': 'mean',            # Ortalama talep ettiği ücret
        'markup_ratio': 'mean',                               # Ortalama fiyat şişirme oranı
        'services_per_beneficiary': 'mean',                   # Hasta başına düşen mükerrer işlem ortalaması
        'daily_service_intensity': 'mean',                    # Günlük operasyon yoğunluğu ortalaması
        'deduction_rate': 'mean'                              # Ortalama devlet kesinti oranı
    }).reset_index()

    print("Doktor bazlı veri seti hazır. Satır sayısı (Doktor sayısı):", len(provider_df))

    # Modele sokacağımız sayısal öznitelikleri seçelim
    model_features = [
        'Number of Services', 'Average Submitted Charge Amount', 
        'markup_ratio', 'services_per_beneficiary', 
        'daily_service_intensity', 'deduction_rate'
    ]

    # 1. Çarpıklığı (Skewness) azaltmak için Log Dönüşümü uygulayalım
    # Negatif değer ihtimaline karşı np.log1p (x + 1) kullanmak güvenlidir.
    provider_df_scaled = provider_df.copy()
    for col in model_features:
        provider_df_scaled[col] = np.log1p(provider_df_scaled[col])

    # 2. Standart Ölçeklendirme (Z-Score Scaling)
    scaler = StandardScaler()
    X = scaler.fit_transform(provider_df_scaled[model_features])

    # X artık K-Means modeline girmeye %100 hazır bir numpy array'idir!
    
    return X, provider_df
    
    
    

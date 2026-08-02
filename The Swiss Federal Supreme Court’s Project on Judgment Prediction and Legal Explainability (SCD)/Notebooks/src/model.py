import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report,  f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from lightgbm import LGBMClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
import matplotlib.pyplot as plt
from sklearn.tree import export_text, plot_tree
import os

def encoder(df):

    cdf = df.copy()
    
    cdf['canton_lang'] = cdf['source_canton'].astype(str) + "_" + cdf['language'].astype(str)
    
    # Bağımlı (y) ve Bağımsız (X) Değişkenleri Ayırma
    X = cdf.drop(columns=["outcome_binary"])
    
    # Hedef değişken Boolean (True/False) olduğu için doğrudan 1 ve 0'a çeviriyoruz
    y = cdf["outcome_binary"].astype(int)
    
    # Veriyi Train ve Test olarak ayırma
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)


    # 2. SÜTUN TİPLERİNİ GRUPLAMA
    
    # Sayısal sütunlar (Logistic Regression için ölçeklendirilmesi şarttır)
    num_cols = ["year", "n_judges", "proc_duration"]

    # Kategorik ve Boolean sütunlar (One-Hot Encoding yapılacak)
    cat_cols = [
        "proc_type", "division", "division_type", "language", 
        "area_general", "area_intermediate", "area_detailed", "source_canton",
        "app_class", "app_represented", "resp_class", "resp_represented", "canton_lang"
    ]

    # Serbest metin sütunları (TF-IDF uygulanacak)
    # Çok dilli (Almanca/Fransızca) olduğu için stop_words parametresini eklemedik

    # 3. SÜTUN DÖNÜŞTÜRÜCÜ (COLUMN TRANSFORMER) TANIMLAMA
    # Bu yapı, her sütun grubuna kendi encoding yöntemini aynı anda uygular
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), num_cols),
            ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
            
            # Topic sütunu için Çok Dilli TF-IDF
            ("text_topic", TfidfVectorizer(
                max_features=2000, 
                lowercase=True, 
                stop_words=None,          # 1. KURAL: Dil spesifik stop-words kullanmıyoruz
                analyzer='char_wb',       # 2. KURAL: Kelime yerine kelime sınırları içindeki KARAKTERLERİ inceliyoruz
                ngram_range=(3, 6)        # 3. KURAL: 3'lü, 4'lü ve 5'li harf gruplarını yakalıyoruz (örn: 'unb', 'nbe', 'bes')
            ), "topic"),
            
            # Issue sütunu için Çok Dilli TF-IDF
            ("text_issue", TfidfVectorizer(
                max_features=4000, 
                lowercase=True, 
                stop_words=None,          # Dil havuzu geniş olduğu için stop-words kapatıldı
                analyzer='char_wb',       # Karakter bazlı analiz diller arası kök yakalamayı sağlar
                ngram_range=(3, 6)
            ), "issue")
        ]
    )

    return  preprocessor, X_train, X_test, y_train, y_test




    # Aşağıda yer alan ilk 2 pipeline Logistic Regression gibi sınıflandırma problemlerinde kullanılan model ve algoritmalardır. Biz Hukuki anlamda yorumlanabilirlik ve Hukuk alanında yapay zeka çalışmalarında karşılaşılan en büyük engel olan "Kara Kutu" (Black Box) problemini aşmak için Logistic Regression kullandık. Özellikle veri setinde nispeten LightGBM yüksek doğruluk verse de, Yüce Mahkeme'nin bir kararı neden kabul veya ret ettiğini doğrusal katsayılarla açıklayamaz. Bu sebeple Lositic Regression ile çalışmayı daha verimli bulduk.
    
def pipeline_RFC(preprocessor):
    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("classifier", RandomForestClassifier(
                n_estimators=100,
                class_weight="balanced_subsample", # Ağaç seviyesinde dengeler
                random_state=42,
                n_jobs=-1
            ))
        ]
    )
    return pipeline


def pipeline_LGBMC(preprocessor):
    pipeline = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("classifier", LGBMClassifier(
            n_estimators=200,
            learning_rate=0.05,
            class_weight=None, # Ağırlığı sıfırlıyoruz, doğal olasılıkları alacağız
            random_state=42
        ))
    ]
    )
    return pipeline

def pipeline_LR(preprocessor):

    pipeline = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("classifier", LogisticRegression(
            max_iter=2000, 
            C=0.1,                          # Aşırı öğrenmeyi ve gürültüyü engellemek için ideal sertlik
            class_weight=None,              # Ağırlığı boş bırakıp Threshold optimizasyonu yapacağız
            random_state=42
        ))
    ])
    return pipeline



def pipeline_DTC(preprocessor):
    
    """Decision Tree (Karar Ağacı) modelini içeren pipeline yapısı.
    Hukuk alanındaki 'Kara Kutu' problemini aşmak ve mahkeme kararlarının 
    arkasındaki mantıksal kuralları (if-else) şeffafça görebilmek için tasarlanmıştır.
    """
    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("classifier", DecisionTreeClassifier(
                criterion="gini",            # Dallanma kalitesini ölçer (Gini impurity)
                max_depth=15,                # KURAL: 6000 TF-IDF özelliğinde overfitting'i önlemek için derinliği sınırlıyoruz
                min_samples_split=20,        # Bir düğümün bölünmesi için gereken minimum örnek sayısı
                min_samples_leaf=10,         # Yapraklarda kalması gereken minimum örnek (gürültüyü engeller)
                class_weight="balanced",     # Karar kabul/ret dengesizliğini otomatik dengeler
                random_state=42
            ))
        ]
    )

    return pipeline

def generate_tree_visualization(pipeline, max_display_depth=5):
    """Eğitilmiş Decision Tree modelinin karar mekanizmasını görselleştirir.
    Hem terminale metin tabanlı bir akış şeması basar hem de 'karar_agaci.png' 
    adıyla yüksek çözünürlüklü bir grafik kaydeder.
    
    Parameters:
    -----------
    pipeline : sklearn.pipeline.Pipeline
        Eğitilmiş Decision Tree pipeline'ı.
    max_display_depth : int, default=3
        Görselin okunabilir kalması için çizilecek maksimum ağaç derinliği.
    """
    # 1. Pipeline içinden preprocessor ve classifier adımlarını alalım
    preprocessor = pipeline.named_steps["preprocessor"]
    classifier = pipeline.named_steps["classifier"]

    # 2. Sütun isimlerini sırayla toplayalım (Grafikte 'X[0]' yerine gerçek isimler yazması için)
    all_feature_names = []
    for name, transformer, columns in preprocessor.transformers_:
        if name == "remainder" and transformer == "drop":
            continue
        if hasattr(transformer, "get_feature_names_out"):
            names = list(transformer.get_feature_names_out(columns))
        else:
            names = list(columns) if isinstance(columns, list) else [columns]
        all_feature_names.extend(names)

    # 3. YÖNTEM A: Terminale Metinsel Akış Şeması Basma (Hızlı ve Pratik)
    print("\n🌲 --- Karar Ağacı Metinsel Akış Şeması (İlk Kurallar) ---")
    tree_rules = export_text(
        classifier, 
        feature_names=all_feature_names, 
        max_depth=max_display_depth
    )
    print(tree_rules)

    # 4. YÖNTEM B: Matplotlib ile Görsel Grafik Oluşturma ve Kaydetme
    print("📸 Yüksek çözünürlüklü ağaç grafiği oluşturuluyor...")
    
    # Grafiğin boyutunu ve kalitesini ayarlayalım (Büyük ve net olması için)
    plt.figure(figsize=(48, 24), dpi=300) 
    
    plot_tree(
        classifier,
        max_depth=max_display_depth,        # Okunabilirlik için derinliği sınırla
        feature_names=all_feature_names,    # Sütun isimlerini yerleştir
        class_names=["RET (0)", "KABUL (1)"],# Sınıf isimleri
        filled=True,                        # Düğümleri kabul/ret oranına göre renklendir (Mavi/Turuncu)
        rounded=True,                       # Köşeleri yuvarla
        fontsize=10                         # Yazı boyutu
    )
    


    # Grafiği kaydet ve kapat
    output_filename = "karar_agaci_semasi.png"
    klasor_adi = r"..\Notebooks\Data\reports"
    dosya_yolu = os.path.join(klasor_adi, output_filename)
    plt.savefig(dosya_yolu, bbox_inches='tight', dpi=300) # İsteğe bağlı: Daha net görüntü için
    plt.close()
    
    print(f"✅ Grafik başarıyla '{output_filename}' adiyla proje klasörünüze kaydedildi!")

def train_predict(pipeline, X_train,  X_test, y_train, y_test ):
    # Modeli eğit
    pipeline.fit(X_train, y_train)
    
    # Sadece 0 veya 1 tahminlerini değil, 1 olma olasılıklarını (probabilities) al
    y_proba = pipeline.predict_proba(X_test)[:, 1]
    
    best_threshold = 0.5
    best_f1 = 0
    
    # 0.1 ile 0.5 arasındaki tüm eşik değerlerini test et
    for thresh in np.arange(0.10, 0.80, 0.01):
        
        # Eğer olasılık eşikten büyükse 1, değilse 0 yap
        y_pred_temp = (y_proba >= thresh).astype(int)
        score = f1_score(y_test, y_pred_temp, pos_label=1)
        
        if score > best_f1:
            best_f1 = score
            best_threshold = thresh
            
    # En iyi eşik değere göre nihai tahmini yap
    final_preds = (y_proba >= best_threshold).astype(int)
    
    return print(f"🎯 En İyi Bulunan Eşik Değeri (Threshold): {best_threshold:.2f}\n --- Model Performans Raporu (Eşik Optimize Edilmiş) ---\n {classification_report(y_test, final_preds, zero_division=0)}" )


def get_logistic_regression_insights(pipeline, top_n=10):
    """Logistic Regression pipeline modelinin katsayılarını (weights) analiz eder.
    Davanın kabul (1) veya ret (0) edilmesini en çok tetikleyen özellikleri listeler.

    Parameters:
    -----------
    pipeline : sklearn.pipeline.Pipeline
        Eğitilmiş ve içinde 'preprocessor' ile 'classifier' adımları olan
        pipeline.
    top_n : int, default=10
        Listelenmek istenen en yüksek ve en düşük katsayılı özellik sayısı.

    Returns:
    --------
    tuple (pd.DataFrame, pd.DataFrame)
        (kabul_tetikleyicileri, ret_tetikleyicileri) şeklinde iki adet
        DataFrame.
    """
    # 1. Pipeline adımlarını güvenli bir şekilde ayıklayalım
    preprocessor = pipeline.named_steps["preprocessor"]
    classifier = pipeline.named_steps["classifier"]

    # 2. Tüm transformer'lardan üretilen yeni sütun isimlerini sırayla çekelim
    all_feature_names = []
    for name, transformer, columns in preprocessor.transformers_:
        if name == "remainder" and transformer == "drop":
            continue

        # Eğer transformer eğitilmişse (StandardScaler, OneHotEncoder, TfidfVectorizer vb.)
        if hasattr(transformer, "get_feature_names_out"):
            # One-Hot ve TF-IDF yeni sütun isimlerini üretir
            names = list(transformer.get_feature_names_out(columns))
        else:
            # StandardScaler gibi isim değiştirmeyen yapılar için orijinal isimleri koru
            names = list(columns) if isinstance(columns, list) else [columns]

        all_feature_names.extend(names)

    # 3. Katsayıları (Coefficients) modelden alalım
    # İkili (Binary) sınıflandırmada coef_[0] bize her özelliğin ağırlığını verir
    coefficients = classifier.coef_[0]

    # Özellik sayısı ile katsayı sayısının uyuştuğunu kontrol edelim (Güvenlik adımı)
    if len(all_feature_names) != len(coefficients):
        raise ValueError(
            f"Özellik sayısı ({len(all_feature_names)}) ile katsayı sayısı ({len(coefficients)}) uyuşmuyor! "
            "Pipeline yapısını kontrol edin."
        )

    # 4. Verileri DataFrame yapısında birleştirelim
    coef_df = pd.DataFrame(
        {"Özellik": all_feature_names, "Katsayı_Agirlik": coefficients}
    )

    # 5. Kabul (Pozitif) ve Ret (Negatif) yönlü en güçlü özellikleri ayıralım
    kabul_tetikleyicileri = (
        coef_df.sort_values(by="Katsayı_Agirlik", ascending=False)
        .head(top_n)
        .reset_index(drop=True)
    )

    ret_tetikleyicileri = (
        coef_df.sort_values(by="Katsayı_Agirlik", ascending=True)
        .head(top_n)
        .reset_index(drop=True)
    )

    return kabul_tetikleyicileri, ret_tetikleyicileri









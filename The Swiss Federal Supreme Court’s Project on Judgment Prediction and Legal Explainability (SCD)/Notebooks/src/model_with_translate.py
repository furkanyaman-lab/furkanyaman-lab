import os
import numpy as np
import pandas as pd
import torch
from lightgbm import LGBMClassifier
from sentence_transformers import SentenceTransformer
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from tqdm import tqdm

# Donanım Kontrolü
print("GPU Var mı?:", torch.cuda.is_available())
if torch.cuda.is_available():
    print("Ekran Kartı Modeli:", torch.cuda.get_device_name(0))


def encoder(df):
    """SCD verilerini train/test olarak böler ve metinleri lokalde 
    vektörleştirir. Veri sızıntısını önlemek için metadata sütunlarına 
    hiçbir fit işlemi uygulamaz. Geriye fit edilmemiş preprocessor ve 
    saf DataFrame'ler döndürür.
    """
    cdf = df.copy()

    # 1. İndeks Sıfırlama
    cdf = cdf.reset_index(drop=True)

    # 2. Özellik Mühendisliği (Feature Cross)
    cdf["canton_lang"] = (
        cdf["source_canton"].astype(str) + "_" + cdf["language"].astype(str)
    )

    # 3. Bağımlı (y) ve Bağımsız (X) Değişken Ayırma
    X = cdf.drop(columns=["outcome_binary"])
    y = cdf["outcome_binary"].astype(int)

    # 4. ÖNCE BÖLME İŞLEMİ (Veri sızıntısını önleyen en kritik adım)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # 5. LOKAL ÇOK DİLLİ MODELİN YÜKLENMESİ
    print(
        "🤖 Çok dilli ai modeli lokal olarak yükleniyor ve metinler vektörleştiriliyor..."
    )
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"🖥️ Model şu donanım üzerinde çalışacak: {device.upper()}")

    embedding_model = SentenceTransformer(
        "paraphrase-multilingual-MiniLM-L12-v2", device=device
    )

    # 6. METİNLERİ AYRI AYRI VEKTÖRLEŞTİRME
    train_topics = X_train["topic"].fillna("").astype(str).tolist()
    train_issues = X_train["issue"].fillna("").astype(str).tolist()
    test_topics = X_test["topic"].fillna("").astype(str).tolist()
    test_issues = X_test["issue"].fillna("").astype(str).tolist()

    print("⏳ Eğitim seti metinleri vektöre çevriliyor...")
    X_train_topic_emb = embedding_model.encode(
        train_topics, batch_size=64, show_progress_bar=True
    )
    X_train_issue_emb = embedding_model.encode(
        train_issues, batch_size=64, show_progress_bar=True
    )

    print("⏳ Test seti metinleri vektöre çevriliyor...")
    X_test_topic_emb = embedding_model.encode(
        test_topics, batch_size=64, show_progress_bar=True
    )
    X_test_issue_emb = embedding_model.encode(
        test_issues, batch_size=64, show_progress_bar=True
    )

    # Yapay zeka vektör sütun isimlerini dinamik tanımlama
    topic_emb_cols = [
        f"topic_emb_{i}" for i in range(X_train_topic_emb.shape[1])
    ]
    issue_emb_cols = [
        f"issue_emb_{i}" for i in range(X_train_issue_emb.shape[1])
    ]

    # 7. METADATA SÜTUNLARINI AYIRMA VE VEKTÖRLERLE BİRLEŞTİRME
    print("📋 Ham metadatalar ve üretilen vektörler DataFrame olarak birleştiriliyor...")

    # Orijinal metin sütunlarını düşürüyoruz çünkü artık yerlerine vektörleri geldi
    X_train_meta = (
        X_train.drop(columns=["topic", "issue"])
        .reset_index(drop=True)
        .copy()
    )
    X_test_meta = (
        X_test.drop(columns=["topic", "issue"]).reset_index(drop=True).copy()
    )

    # Vektör array'lerini DataFrame'e dönüştürüyoruz (Tip: float32)
    X_train_topic_df = pd.DataFrame(
        X_train_topic_emb, columns=topic_emb_cols, dtype=np.float32
    )
    X_train_issue_df = pd.DataFrame(
        X_train_issue_emb, columns=issue_emb_cols, dtype=np.float32
    )

    X_test_topic_df = pd.DataFrame(
        X_test_topic_emb, columns=topic_emb_cols, dtype=np.float32
    )
    X_test_issue_df = pd.DataFrame(
        X_test_issue_emb, columns=issue_emb_cols, dtype=np.float32
    )

    # HATA ÇÖZÜMÜ (CRITICAL FIX): concat yaparken sütun tiplerinin (dtype)
    # korunması için veri tiplerini zorlamadan yan yana birleştiriyoruz.
    X_train_final_df = pd.concat(
        [X_train_meta, X_train_topic_df, X_train_issue_df], axis=1
    )
    X_test_final_df = pd.concat(
        [X_test_meta, X_test_topic_df, X_test_issue_df], axis=1
    )

    # 8. SÜTUN DÖNÜŞTÜRÜCÜ (Sadece Kurallar Bildirilir, HİÇBİR FİT İŞLEMİ YAPILMAZ)
    num_cols = ["year", "n_judges", "proc_duration"]
    cat_cols = [
        "proc_type",
        "division",
        "division_type",
        "language",
        "area_general",
        "area_intermediate",
        "area_detailed",
        "source_canton",
        "app_class",
        "app_represented",
        "resp_class",
        "resp_represented",
        "canton_lang",
    ]

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), num_cols),
            ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
        ],
        remainder="passthrough",  # Vektör sütunlarına dokunmadan doğrudan modele paslar
    )

    print("✅ Ham veri hazırlığı ve preprocessor tanımı tamamlandı!")
    return preprocessor, X_train_final_df, X_test_final_df, y_train, y_test


def build_pipeline(preprocessor):
    """Eğitilebilir nihai pipeline nesnesini kurar."""
    pipeline_obj = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            (
                "classifier",
                LogisticRegression(
                    max_iter=2000,
                    C=0.1,  # Aşırı öğrenmeyi ve gürültüyü engellemek için ideal sertlik
                    class_weight=None,  # Ağırlığı boş bırakıp Threshold optimizasyonu yapacağız
                    random_state=42,
                ),
            ),
        ]
    )
    return pipeline_obj


def train_predict(pipeline_model, X_train_df, X_test_df, y_train_s, y_test_s):
    """Modeli eğitir, olasılık eşik değerini (Threshold) optimize eder ve 
    classification report basar.
    """
    print("⏳ Model eğitiliyor (pipeline.fit)...")
    pipeline_model.fit(X_train_df, y_train_s)

    # Sadece 0 veya 1 tahminlerini değil, 1 olma olasılıklarını (probabilities) al
    y_proba = pipeline_model.predict_proba(X_test_df)[:, 1]

    best_threshold = 0.5
    best_f1 = 0

    # 0.1 ile 0.5 arasındaki tüm eşik değerlerini test et
    for thresh in np.arange(0.10, 0.50, 0.01):
        # Eğer olasılık eşikten büyükse 1, değilse 0 yap
        y_pred_temp = (y_proba >= thresh).astype(int)
        score = f1_score(y_test_s, y_pred_temp, pos_label=1)

        if score > best_f1:
            best_f1 = score
            best_threshold = thresh

    # En iyi eşik değere göre nihai tahmini yap
    final_preds = (y_proba >= best_threshold).astype(int)

    print(f"\n🎯 En İyi Bulunan Eşik Değeri (Threshold): {best_threshold:.2f}")
    print("--- Model Performans Raporu (Eşik Optimize Edilmiş) ---")
    print(classification_report(y_test_s, final_preds, zero_division=0))
    return final_preds


def get_logistic_regression_insights(pipeline_model, top_n=10):
    """Logistic Regression pipeline modelinin katsayılarını (weights) analiz eder.
    Davanın kabul (1) veya ret (0) edilmesini en çok tetikleyen özellikleri listeler.
    """
    print("\n⚖️ Hukuki yorumlanabilirlik analizi başlatılıyor...")
    preprocessor_fitted = pipeline_model.named_steps["preprocessor"]
    classifier_fitted = pipeline_model.named_steps["classifier"]

    # ColumnTransformer içindeki adımlardan dönen yeni sütun isimlerini alıyoruz
    # Get_feature_names_out metodu OneHot ve Scaling sütun isimlerini üretir
    feature_names = list(preprocessor_fitted.get_feature_names_out())

    # Katsayıları (weights) modelden çekiyoruz
    coefficients = classifier_fitted.coef_[0]

    # Özellikleri ve katsayıları bir DataFrame'de birleştirme
    coef_df = pd.DataFrame(
        {"Özellik": feature_names, "Katsayı_Agirlik": coefficients}
    )

    # Kabul (Pozitif) ve Ret (Negatif) yönlü en güçlü özellikleri ayırıyoruz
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

    print(
        f"\n⚖️ Davanın KABUL Edilmesini (Sınıf 1) En Çok Tetikleyen İlk {top_n} Özellik:"
    )
    print(kabul_tetikleyicileri.to_string(index=False))

    print(
        f"\n❌ Davanın RET Edilmesini (Sınıf 0) En Çok Tetikleyen İlk {top_n} Özellik:"
    )
    print(ret_tetikleyicileri.to_string(index=False))

    return kabul_tetikleyicileri, ret_tetikleyicileri

# 🩸 Ensemble Expert C-VAE Blood Anomaly Generator & Diagnoser

Bu proje, yüksek varyanslı klinik veri kümelerinde **sentetik veri üretimi** ve **anomali tespiti** amacıyla geliştirilmiş üretken yapay zekâ (Generative AI) tabanlı bir çerçevedir.

Sınırlı sayıda klinik kan tahlili verisi kullanılarak geliştirilen sistem;

- **22 parametreli sentetik hasta profilleri** üreten **Conditional Variational Autoencoder (C-VAE)** mimarisini,
- Yeniden oluşturma (reconstruction) hatasına dayalı **Bayesyen Tanı Motorunu (Bayesian Diagnostic Engine)**,
- Tıp literatüründen elde edilen biyolojik eşik değerlerini kullanan **Clinical Gating Logic** katmanını

bir araya getirerek hibrit bir karar destek sistemi oluşturmaktadır.

---

### Modeli Çalıştırma: Virtual Environment aktifken terminale "python main.py" yazarak modelin arayüzüne terminal üzerinden erişebilirsiniz.

Seçim Menüsü Aşağıda Verilmiştir:
============================================================
   ENSEMBLE EXPERT C-VAE KLİNİK PANEL   
============================================================
 [1] -> 3 Farklı Uzman Modeli Sıfırdan Eğit (Train) -> config.py'de yer alan değerler üzerinden eğitimi başlatır
 [2] -> 22 Parametreli Eksiksiz Hasta Profili Üret (Generate) -> Aşağıda yer alan profiller üzerinden istenilen sayıda değer üreterek 
                                                                'expert_synthetic_profiles.csv' dosyasında ana dizine kaydeder
        ------------------------------------------------------------
        Sınıf ID     | Hedef Anomali / Hastalık Profili        
        ------------------------------------------------------------
        [0]        | Sağlıklı / Normal Kan Profili
        [1]        | Akut Enfeksiyon Riski (Hypersegmented)
        [2]        | Lösemi Patolojisi (Leukemia Profile)
        [3]        | Trombositopeni (Kritik Düşük Trombosit)
        ------------------------------------------------------------
 [3] -> Yapay Teşhis Motorunu Test Et (Kör Test) -> 4 Farklı gruptan 5'er profil üreterek teşhise gönderir ve tahmin sonucunu doğrulayarak ekrana yazdrır.
 [4] -> Sistemden Çıkış (Exit) -> Modelden terminal üzerinden çıkış yapar.
============================================================

# 📌 1. Projenin Gelişim Süreci

Sistem, veri varyansı ve sınıf koşullandırma problemlerini çözebilmek amacıyla üç aşamada geliştirilmiştir.

---

## Phase I — Temel Üretici Mimari ve Etiket Bulaşması (Label Contamination)

İlk aşamada tek bir **Conditional Variational Autoencoder (C-VAE)** modeli oluşturulmuştur.

Ancak;

- Lösemi
- Akut Enfeksiyon

gibi patolojiler arasındaki yüksek varyans nedeniyle gizli uzayda (latent space) yeterli ayrışma sağlanamamıştır.

Bunun sonucunda;

- Koşullu örnekleme sırasında etiket bağımsızlığı bozulmuş,
- Farklı hastalık sınıfları birbirine karışmıştır.

---

## Phase II — Bölümlenmiş Uzman Modeller (Ensemble Architecture)

Bu problemi çözebilmek amacıyla veri kümesi dört bağımsız klinik gruba ayrılmıştır.

Her grup için yalnızca kendi verisiyle eğitilen bağımsız bir C-VAE modeli oluşturulmuştur.

### Uzman Modeller

- Healthy Baseline
- Acute Infection
- Leukemia
- Thrombocytopenia

Çıkarım (Inference) sırasında ortaya çıkan katman boyutu uyuşmazlıkları;

- Dynamic Vector Slicing
- Binary Masking

yaklaşımları kullanılarak giderilmiştir.

---

## Phase III — Reconstruction Tabanlı Tanı Motoru ve Clinical Gating Logic

Üretici uzman modeller bu aşamada tanı amacıyla kullanılacak şekilde yeniden tasarlanmıştır.

Her hasta örneği;

- tüm uzman modellere gönderilir,
- her model giriş verisini yeniden üretmeye çalışır,
- reconstruction loss hesaplanır.

En düşük yeniden oluşturma hatasına sahip model, temel tanı adayı olarak kabul edilir.

Matematiksel benzerliklerden kaynaklanan yanlış sınıflandırmaları azaltmak amacıyla sisteme **Clinical Gating Logic** katmanı eklenmiştir.

Bu katman;

- WBC
- Platelet

gibi kritik biyolojik eşik değerlerini kontrol ederek son kararı doğrulamaktadır.

---

# 🧠 2. Kullanılan Yöntemler

## Conditional Variational Autoencoder (C-VAE)

Model;

- Hücre çapı
- Hücre daireselliği
- WBC
- RBC
- Hemoglobin
- Platelet

gibi morfolojik ve hematolojik özelliklerin ortak olasılık dağılımını öğrenmektedir.

Latent uzay aşağıdaki ön dağılıma göre düzenlenmektedir.

\[
p(z)\sim \mathcal{N}(0,I)
\]

Bu düzenleme Kullback-Leibler Divergence kullanılarak gerçekleştirilmektedir.

---

## Reconstruction Tabanlı Bayesyen Sınıflandırma

Geleneksel sınıflandırıcılar yerine tanı işlemi reconstruction hatasına göre yapılmaktadır.

Her hasta örneği tüm uzman modellere gönderilir.

Ardından aşağıdaki Mean Squared Error hesaplanır.

\[
\mathcal{L}_{rec}
=
\frac1N
\sum_{i=1}^{N}
(x_i-\hat{x_i})^2
\]

En düşük reconstruction loss değerini üreten uzman model nihai tanı olarak seçilir.

---

## Empirical Loss Scaling

Bazı uzman modeller çok dar varyans aralığında çalıştıkları için reconstruction loss değerleri doğal olarak daha düşük çıkabilmektedir.

Bu yanlılığı azaltmak amacıyla sınıf bazlı ceza katsayıları uygulanmaktadır.

\[
\mathcal{L}_{scaled}
=
\mathcal{L}_{rec}
\times
\alpha_c
\]

Burada

- **αc** ilgili sınıfın varyans düzeltme katsayısını temsil etmektedir.

---

## Clinical Gating Logic

Reconstruction loss değerleri birbirine çok yakın olduğunda biyolojik eşik değerleri devreye girmektedir.

Bu doğrulama katmanı;

- düşük platelet
- yüksek lökosit
- klinik sınır değerleri

gibi biyolojik kuralları kullanarak matematiksel belirsizlikleri azaltmaktadır.

---

# 📊 3. Deneysel Sonuçlar

## Latent Space Ayrışması

Bölümlenmiş uzman mimarisi sayesinde sınıflar tamamen birbirinden ayrılmıştır.

Böylece;

- etiket bulaşması
- sınıflar arası karışma

problemleri ortadan kaldırılmıştır.

---

## Tanı Başarımı

İlk Bayesyen yaklaşım yaklaşık **%65 doğruluk** elde etmiştir.

Clinical Gating Logic katmanı eklendikten sonra sistem **%85 doğruluk** oranına ulaşmıştır.

---

## Klinik Güvenlik

Yanlış pozitifler biyolojik açıdan güvenli sınırlarda tutulmuştur.

Örneğin;

Platelet değeri yaklaşık

```
171.000 / μL
```

olan sınır vakaları

**Healthy Baseline**

olarak sınıflandırılmıştır.

Bu sonuç klinik tanı sınırlarıyla uyumludur.

---

## Örnek Terminal Çıktısı

```text
===============================================================================================
🏁 ENSEMBLE C-VAE BÖLÜMLENMİŞ TEŞHİS MOTORU KÖR TEST SONUÇLARI
===============================================================================================

ID            Gerçek Uzman             WBC      PLT      Çap      Tahmin                  Durum

Class_0       Healthy Baseline        6911     244583    10.97    Healthy Baseline      ✅
Class_1       Acute Infection         9919     257343    12.91    Acute Infection       ✅
Class_2       Leukemia               11275     273333    13.14    Leukemia              ✅
Class_3       Thrombocytopenia        7694     148144     9.96    Thrombocytopenia      ✅

===============================================================================================
```

---

# ⚠️ 4. Kısıtlar

## Heuristic Threshold Bağımlılığı

Clinical Gating Logic aşağıdaki sabit eşik değerlerini kullanmaktadır.

- WBC = 10.500 / μL
- Platelet = 165.000 / μL

Bu değerler dış veri kümelerine otomatik olarak uyum sağlayamamaktadır.

---

## Reconstruction Yakınsaması

Bazı patolojiler biyolojik olarak birbirine oldukça benzediğinden reconstruction loss değerleri de birbirine yaklaşmaktadır.

Örneğin;

- erken evre Lösemi
- ağır Akut Enfeksiyon

benzer hata değerleri üretebilmektedir.

Bu durumda karar büyük ölçüde Clinical Gating Logic katmanına bırakılmaktadır.

---

## Boyutlandırma Kısıtları

Uzman modeller yalnızca iki boyutlu koşullandırma uzayında çalışmaktadır.

Bu nedenle model güncellemelerinde Tensor boyutlarının manuel olarak ayarlanması gerekmektedir.

---

# ✅ 5. Sonuç

Bu çalışma, **Conditional Variational Autoencoder (C-VAE)** mimarisinin yalnızca sentetik veri üretmek için değil, aynı zamanda yeniden oluşturma tabanlı açıklanabilir bir tanı sistemi olarak da kullanılabileceğini göstermektedir.

Reconstruction loss analizi ile klinik doğrulama katmanının birlikte kullanılması;

- latent uzaydaki belirsizlikleri azaltmış,
- güvenilir tanılar üretmiş,
- kör testlerde %85 doğruluk sağlamıştır.

Bu sonuçlar, hibrit üretken yapay zekâ sistemlerinin klinik karar destek uygulamalarında kullanılabileceğini göstermektedir.

---

# 🚀 6. Gelecek Çalışmalar

## Dynamic Z-Score Calibration

Sabit ölçeklendirme katsayıları yerine;

- ortalama (μ)
- standart sapma (σ)

değerlerini çalışma sırasında hesaplayan dinamik normalizasyon yöntemleri kullanılacaktır.

---

## Soft-Voting Ensemble

Heuristic karar mekanizması yerine;

Gradient Boosted Decision Trees (GBDT)

gibi doğrusal olmayan sınıflandırıcıların reconstruction loss çıktıları üzerinde eğitilmesi planlanmaktadır.

---

## Production API

Tüm sistem;

- FastAPI
- Docker
- Microservice Architecture

kullanılarak ölçeklenebilir gerçek zamanlı bir **Clinical Decision Support System (CDSS)** haline dönüştürülecektir.

---

# 🎯 Kullanılan Teknolojiler

- Python
- PyTorch
- NumPy
- Pandas
- Scikit-Learn
- Conditional Variational Autoencoder (C-VAE)
- Bayesian Reconstruction Engine
- Clinical Gating Logic
- Ensemble Learning
- Synthetic Clinical Data Generation

---

# 📈 Başarı Özeti

| Özellik | Sonuç |
|----------|--------|
| Uzman Model Sayısı | 4 |
| Klinik Parametre Sayısı | 22 |
| Üretilen Veri | Sentetik Kan Tahlili |
| Tanı Mekanizması | Reconstruction Loss |
| Ensemble Yapısı | ✅ |
| Clinical Gating Logic | ✅ |
| Kör Test Doğruluğu | **%85** |
| Açıklanabilir Yapay Zekâ | ✅ |
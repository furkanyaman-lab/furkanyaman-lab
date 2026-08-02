# Healthcare Fraud & Waste Analytics using K-Means Clustering

Sağlık sigortacılığı ve finansal denetim dünyasında yapay zeka tabanlı bir **Suistimal ve İsraf Analitiği (Fraud, Waste & Abuse - FWA)** projesidir. Proje, **CMS (Centers for Medicare & Medicaid Services) Part B** veri seti üzerinde gözetimsiz öğrenme (Unsupervised Learning) yöntemiyle, kendi popülasyonundan radikal şekilde sapan şüpheli sağlık sağlayıcılarını (doktor/klinik) tespit etmeyi amaçlar.

---

## 📌 Proje Özeti & İş Değeri (Business Value)

Sağlık sektöründeki finansal kaçaklar, her yıl sigorta fonlarının milyarlarca dolar zarara uğramasına neden olmaktadır. Bu projede, hiçbir etiketli veri (Ground Truth) kullanılmadan, tamamen **veri madenciliği ve mesafe tabanlı makine öğrenmesi algoritması (K-Means)** kullanılarak:
* 100.000 satırlık karmaşık bir veri yığınından en şüpheli **896 sağlayıcı (%0.89)** izole edilmiştir.
* Geliştirilen özgün rasyolar (Feature Engineering) sayesinde, insan gözüyle fark edilmesi imkansız olan **3 farklı sahtekarlık/istismar kalıbı** deşifre edilmiştir.

---


## 📈 Proje Aşamaları

### 1. Veri Ön İşleme & NaN Yönetimi (`preprocesser.py`)
* **Veri Tipi Düzeltmeleri:** Metinsel (`str`) olarak kalmış tüm finansal ve hacimsel sütunlar (binlik ayraçlar ve gürültüler temizlenerek) `float` tipine dönüştürülmüştür.
* **Akıllı NaN Doldurma:** Sayısal alanlardaki eksik veriler, genel ortalama yerine sağlayıcıların kendi uzmanlık alanlarına (**Provider Type**) göre gruplanarak dinamik olarak doldurulmuştur.

### 2. Sektörel Özellik Mühendisliği (Feature Engineering)
K-Means'in sadece zengin/fakir ayrımı yapmasını engellemek amacıyla, davranışsal anomalileri yakalayacak rasyolar üretilmiştir:
* **Fiyat Şişirme Oranı (Markup Ratio):** $\frac{\text{Average Submitted Charge Amount}}{\text{Average Medicare Allowed Amount}}$
* **Mükerrer İşlem Oranı (Services per Beneficiary):** $\frac{\text{Number of Services}}{\text{Number of Medicare Beneficiaries}}$
* **Günlük İşlem Yoğunluğu (Daily Service Intensity):** $\frac{\text{Number of Services}}{\text{Number of Distinct Medicare Beneficiary/Per Day Services}}$
* **Devlet Kesinti Oranı (Deduction Rate):** $\frac{\text{Average Submitted Charge Amount} - \text{Average Medicare Payment Amount}}{\text{Average Submitted Charge Amount}}$

### 3. Modelleme & Boyut Azaltma (K-Means & PCA)
* Çarpık (skewed) finansal verileri ehlileştirmek amacıyla **Log Dönüşümü (`np.log1p`)** ve **StandardScaler** uygulanmıştır.
* **Elbow ve Silhouette** yöntemleriyle optimum küme sayısı $K = 4$ olarak seçilmiştir.
* **PCA (Principal Component Analysis)** kullanılarak 6 boyutlu veri, varyansın **%70.6**'sını koruyacak şekilde 2 boyuta indirgenmiş ve görselleştirilmiştir.

---

## 📊 Bulgular ve Görselleştirme

### PCA ve Kümeleme Grafiği
Modelin eğilmesi sonucunda, merkezlerden en uzak `%1'lik` dilimde yer alan ve anomali olarak işaretlenen doktorlar kırmızı **X** ile gösterilmiştir.

> *Not: Projenizde ürettiğiniz `output.jpg` grafiğinizi bu dizine ekleyip aşağıda gösterebilirsiniz.*
![K-Means ve PCA ile Anomali Tespiti](output.jpg)

### Sektörel Risk Analiz Raporu (`evaluator.py` Çıktısı)

Modelin ayırdığı normal popülasyon ile şüpheli popülasyon makro düzeyde kıyaslandığında ortaya çıkan risk tablosu şu şekildedir:

| Metrik | Normal Sağlayıcılar | Şüpheli Sağlayıcılar | Risk Faktörü (Katı) |
| :--- | :--- | :--- | :--- |
| **Markup Ratio** (Fiyat Şişirme) | 3.37 | 35.61 | **10.5 Kat** |
| **Services per Beneficiary** (Mükerrer İşlem) | 2.75 | 168.84 | **61.3 Kat** |
| **Daily Service Intensity** (Günlük Yoğunluk) | 1.51 | 38.68 | **25.5 Kat** |
| **Deduction Rate** (Devlet Kesinti Oranı) | 0.64 | 0.77 | **1.2 Kat** |

---

## 🔍 Deşifre Edilen Sahtekarlık Paternleri (Case Studies)

Geliştirilen model, denetim ekiplerine nokta atışı hedef sunmak üzere 3 farklı suistimal tipini başarıyla izole etmiştir:

1. **Hacim İstismarı & İmkansız Gün (NPI: 1053372649):** Fiyat şişirme oranı normal (1.86 kat) olmasına rağmen, günlük işlem yoğunluğu **601** ve hasta başına düşen işlem sayısı **4211** olan sağlayıcı. (Fiziksel ve zamansal olarak imkansız bir gün faturası - *Impossible Day*).
2. **Ekstrem Fiyat Manipülasyonu (NPI: 1093006751):** İşlem hacmi tamamen normal sınırlardayken, devletin yasal üst sınırının tam **1428 katı** fatura talep eden sağlayıcı (*Phantom Billing / Upcoding*).
3. **Agresif Hibrit Risk (NPI: 1881686848):** Hem piyasanın 736 katı fiyat talep eden hem de hasta başına 32 kat daha fazla işlem gösteren kombine yüksek riskli profil.


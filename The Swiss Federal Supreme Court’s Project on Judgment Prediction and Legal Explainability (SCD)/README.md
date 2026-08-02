# İsviçre Federal Yüce Mahkemesi Karar Tahmini ve Hukuki Açıklanabilirlik Projesi (SCD)

Bu proje, **İsviçre Federal Yüce Mahkemesi (SCD)** kararlarının metadatalarını ve çok dilli (Almanca, Fransızca, İtalyanca) dava özetlerini inceleyerek mahkemenin nihai kararını (**Kabul / Ret**) tahmin etmek amacıyla geliştirilmiştir [SCD]. 

Projede iki farklı yaklaşım kıyaslanarak "Yapay Zeka Açıklanabilirliği" (XAI) ve "Yorumlanabilirlik" (Interpretability) sınırları test edilmiştir [SCD].

## 📁 Çift Kulvarlı Proje Mimarisi

Proje, veri hazırlama ve modelleme süreçlerinde birbiriyle uyumlu iki farklı felsefe sunar:

1. **Anlamsal Derin Öğrenme Hattı (`model_with_translate.py` & `03_modeling_with_translate.ipynb`):** 
   Metinleri dilden bağımsız anlamsal uzayda eşleyen çok dilli **Sentence-Transformer (`paraphrase-multilingual-MiniLM-L12-v2`)** modelini kullanır ve olasılık tabanlı **Logistic Regression** ile kararları tahmin eder.
2. **Geleneksel Metin Madenciliği Hattı (`model.py` & `03_modeling.ipynb`):** 
   Metinleri karakter bazlı çok dilli **TF-IDF** ile sayısallaştırır ve mahkemenin karar mekanizmasını katı kurallarla ortaya koyan **Decision Tree (Karar Ağacı)** algoritmasını eğitir.

### 🗂️ Dosya Düzeni
```text
├── src/
│   ├── data_loader.py         # Ham veri setinin yüklenmesi ve temizlenmesi
│   ├── evaluator.py          # Model değerlendirme ve hata analizi metrikleri
│   ├── model_with_translate.py # Yaklaşım 1: S-BERT + Logistic Regression Pipeline
│   ├── model.py              # Yaklaşım 2: TF-IDF + Decision Tree Pipeline
│   └── preprocesser.py       # Veri önişleme kuralları
├── 01_eda.ipynb              # Keşfedici Veri Analizi
├── 02_preprocessing.ipynb    # Veri temizleme adımları
├── 03_modeling_with_translate.ipynb # Modelleme 1: Transformer & Katsayı Analizleri
├── 03_modeling.ipynb         # Modelleme 2: TF-IDF & Karar Ağacı Kuralları
└── 04_evaluation.ipynb       # Nihai model testleri ve performans kıyaslamaları
```

---

## 🏗️ Model Stratejisi: "Kara Kutu" Problemini Aşmak

Ağaç tabanlı karmaşık modeller (LightGBM, Random Forest) bu veri setinde yüksek doğruluk verse de, Yüce Mahkeme'nin bir kararı neden kabul veya ret ettiğini şeffaf bir şekilde açıklayamazlar. Bu projede açıklanabilirlik iki farklı yöntemle sağlanmıştır:
* **Logistic Regression:** Her hukuki özelliğe pozitif veya negatif bir ağırlık katsayısı vererek genel eğilimleri gösterir.
* **Decision Tree:** Mahkemenin karar verirken takip ettiği mantıksal akış şemasını (If-Else kurallarını) net bir şekilde çizer.

---

## 📊 Model Performansları ve Ayırt Edicilik Gücü

Veri setindeki %86 Ret - %14 Kabul dengesizliğine karşı uygulanan **Olasılık Eşik Değeri Optimizasyonu (Threshold Tuning = 0.21)** ile modellerin başarı çizgisi maksimize edilmiştir [SCD].

* **ROC-AUC Skoru (%83):** Her iki model mimarisi de pozitif ve negatif sınıfları ayırt etme konusunda %83 temel başarı alanına (AUC) sahiptir [SCD].
* **Genel Doğruluk (Accuracy):** Modeller test setinde %81 genel doğruluk seviyesini korumaktadır.

---

## ⚖️ Hukuki Değerlendirme ve Model Çıkarımları

Eğitilen modeller, İsviçre adli sistemine dair çok somut ve veri setinin kod kılavuzunu (codebook) doğrulayan hukuki kalıplar keşfetmiştir. Veri setindeki `n_judges` (Hakim Yapısı) sütunu şu gerçek adli kategorileri temsil etmektedir:
* **`1.0` (Tek Hakim Prosedürü):** Bariz şekilde usulsüz veya temelsiz olup hızlıca reddedilen davalar.
* **`2.0` (Genişletilmiş Heyet):** İçtihat değiştirecek ya da anayasal önem taşıyan 5+ hakimli kritik davalar.
* **`3.0` (Standart Olağan Heyet):** Yüksek mahkemenin olağan kararlarını veren 3 hakimli varsayılan kurul.

### 🌲 1. Karar Ağacı (Decision Tree) Mantıksal Akış Analizi
Karar ağacının kuralları, yüksek mahkemenin karar verirken uyguladığı hiyerarşik filtreleri ve adli mantığı net olarak gösterir:

* **Adli İşleyiş Kırılımı (Rutin vs. Sıra Dışı Süreçler):** Ağacın kökündeki ilk ayrım `n_judges <= -0.45` kuralıdır [SCD]. Model, adli sistemin rutin akışını oluşturan **`3.0` (Standart Heyet)** davaları ile ekstrem uçları temsil eden **`1.0` (Tek Hakim)** ve **`2.0` (Genişletilmiş Heyet)** davalarını birbirinden ayırır [SCD]. 
* **Sıra Dışı Davalar Kulvarı (`1.0` ve `2.0` Veri Grubu):** Standart 3 hakimli kurulun dışına çıkan bu ekstrem kulvarda davaların kaderini metin içerisindeki çok spesifik dil kodları belirler. Metin içinde geçen `ric` (recours / itiraz) kökü doğrudan kabul (`class: 1`) olasılığını tetiklerken, `autori` (autorités / resmi otoriteler) kökü davanın usulden ret (`class: 0`) ile sonuçlanacağını kesinleştirir.
* **Olağan Davalar Kulvarı (`3.0` Standart Heyet Grubu):** Hakim yapısı rutin akışta olduğunda (`3.0`), model karmaşık bir inceleme başlatır ve baktığı ikinci en büyük kriter **`proc_duration` (Yargılama Süresi)** olur [SCD]. 
* **Yargılama Süresi Sınırı (`proc_duration <= -0.24`):** Yüksek mahkemede çok hızlı sonuçlanan davalar (`proc_duration <= -0.24`), davanın esasına girilmeden usul eksiklikleri nedeniyle hızlıca elenen gruptur [SCD]. Bu kolda eğer dava bir `Criminal` (Ceza) davası ise ve metinde ceza uyuşmazlığı kökleri (`strafs`) yoğunsa, davanın reddedilme eğilimi katı kurallarla kesinleşir.
* **Aktör Baskısı ve Avukat Gücü:** Olağan ve uzun süren kurullarda (`proc_duration > -0.24`), davayı açan taraf bir devlet kurumuysa (`app_class_state > 0.50`) ve profesyonel bir avukatla temsil ediliyorsa (`app_represented_True > 0.50`), kabul (`class: 1`) oranı tepe noktasına ulaşır. Buna karşın davacının avukatsız olması (`app_represented_True <= 0.50`), modelin alt dallarda doğrudan ret kararı vermesine yol açar.

### ⚖️ 2. Logistic Regression Katsayı Eğilimleri
Karar ağacının katı mantıksal akışını destekleyecek şekilde doğrusal modelde de şu eğilimler mühürlenmiştir:

* **🟩 Davanın KABUL Edilmesini En Çok Tetikleyen Unsurlar:**
  * **Hakim Yapısı (`n_judges`):** Davaya bakan heyet büyüdükçe davanın kabul edilme (alt mahkeme kararının bozulma) ihtimali doğrusal olarak artmaktadır. Önemli içtihat değişiklikleri sadece büyük kurullarda yapılır.
  * **Davacı Türü (`app_class_state`):** Davayı açan taraf bir kamu kurumu olduğunda kabul oranı yükselmektedir. Bu durum, devlet kurumlarının davaları Yüce Mahkeme'ye taşımadan önce çok sıkı bir hukuki süzgeçten geçirdiğini kanıtlar.
  * **Hukuk Alanı (`area_detailed_Ergänzungsleistung`):** Sosyal güvenlik ve ek yardımlarla ilgili alt mahkeme kararlarının, sosyal devlet ilkesi gereği Yüce Mahkeme tarafından daha yüksek hassasiyetle kabul yönünde incelendiği doğrulanmıştır.

* **🟥 Davanın RET Edilmesini En Çok Tetikleyen Unsurlar:**
  * **Yargılama Türü (`proc_type_Revision`):** İade-i muhakeme (yargılamanın yenilenmesi) taleplerinin reddedilme eğilimi modelin en güçlü negatif katsayısıyla (-1.42) mühürlenmiştir.
  * **Avukatsız Temsil (`app_represented_False`):** Davacının bir avukatının olmaması, davanın doğrudan ret yönüne kaymasına neden olmaktadır. Argümantasyonun profesyonelce yapılmadığı durumlarda mahkemenin davayı esasa girmeden usulden reddettiği matematiksel olarak kanıtlanmıştır.
  * **Davacının Gerçek Kişi Olması (`app_class_natural`):** Bireysel vatandaşların açtığı davaların reddedilme katsayısı (-0.71), kamu kurumlarına kıyasla oldukça yüksektir.

---

## 🔍 Hata Analizi ve Sınırlar
Modelin mutlak hata sayısının en yüksek olduğu yerler İsviçre'nin dava hacmi en büyük kantonları olan **Zürih (ZH)**, **Cenevre (GE)** ve **Vaud (VD)** bölgeleridir [SCD]. Bu kantonlardaki gürültü payı, çok dilli hukuk metinlerinde karakter bazlı n-gram modelinin anlamsal sınırlarını göstermektedir. Gelecek çalışmalarda diller arası tam anlamsal köprü kurabilen derin öğrenme tabanlı transformatörlerin entegrasyonu derinleştirilecektir.

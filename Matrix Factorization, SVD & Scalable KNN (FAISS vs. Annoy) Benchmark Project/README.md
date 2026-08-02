# 🎮 Scalable Item-Based Video Game Recommender System
## Matrix Factorization, SVD & Scalable KNN (FAISS vs. Annoy) Benchmark Project

Bu proje, Amazon Video Games veri seti kullanılarak geliştirilmiş, endüstriyel standartlarda ve yüksek ölçeklenebilirliğe sahip bir **Ürün Tabanlı İşbirlikçi Filtreleme (Item-Based Collaborative Filtering)** öneri sistemidir. 

Projenin temel amacı; klasik KNN algoritmalarının büyük veride yaşadığı **"Boyutun Laneti" (Curse of Dimensionality)** ve yüksek hesaplama maliyeti problemlerini, **Matrix Factorization (SVD)** ve **Gelişmiş Vektör Arama Motorları (FAISS & Annoy)** kullanarak aşmaktır.

---

## 🛠️ Sistem Mimarisi & Proje Aşamaları

Proje, temiz kod yapısı (Single Responsibility) gözetilerek tamamen modüler fonksiyonlar halinde `src/` dizini altında yapılandırılmıştır.

##### Verisetlerine boyutları nedeniyle GitHub Repo'sunda yer verilmemiştir. Verisetlerine "Data" klasöründe yer alan "readme_data.md" dosyası içerisinde yer alan linklerden ulaşabilirsiniz.

### 1. Veri Ön İşleme & Seyrek Matris (Sparse Matrix) İnşası
*   Kullanıcı ve oyun etkileşimleri (`user_id` ve `parent_asin`) kategorik kodlara dönüştürülmüştür.
*   Bellek optimizasyonu amacıyla veriler **SciPy CSR (Compressed Sparse Row) Matrix** yapısında saklanmıştır.
*   **Matris Yapısı:** 17,064 Benzersiz Oyun × 117,287 Benzersiz Kullanıcı.

### 2. TruncatedSVD ile Boyut Azaltma (Embedding Extraction)
*   Değersel ayrıştırma yapılarak 117 bin kullanıcılı devasa boyut, oyunların gizli özelliklerini temsil eden **512 boyutlu yoğun (dense) embedding vektörlerine** indirilmiştir.
*   **Optimizasyon Mantığı (Azalan Verimler Kanunu):** 128 bileşende %16 olan açıklanan toplam varyans oranı, 512 bileşende **%32.49** seviyesine çıkarılarak bilgi koruma ve hesaplama maliyeti arasında optimum denge (trade-off) kurulmuştur.

### 3. Vektör Arama Motorları (KNN İnşası)
*   **FAISS (Facebook AI Similarity Search):** Kosinüs benzerliği hesaplamak adına L2 normalizasyonu uygulanmış ve tam (exact) KNN araması için `IndexFlatIP` indeksi kurulmuştur.
*   **Annoy (Spotify):** Uzayı rastgele izdüşüm ağaçlarına (Random Projection Trees) bölerek yaklaşıksal (approximate) KNN araması yapması için 10 ağaçlı (`n_trees=10`) bir model inşa edilmiştir.

---

## 📊 Deneysel Bulgular & Performans Karşılaştırması (Benchmark Raporu)

Sistemin üretim ortamındaki (production-ready) başarısı, rastgele seçilen sorgular üzerinden `evaluator.py` betiği ile nesnel metriklerle test edilmiştir.

| Metrik | FAISS (Exact KNN) | Annoy (Approximate KNN) | Değerlendirme / Kazanan |
| :--- | :--- | :--- | :--- |
| **Algoritma Tipi** | Kesin / Tam En Yakın Komşu | Yaklaşıksal En Yakın Komşu | FAISS matematiksel kesinlik sunar; Annoy ise alanı bükerek arar. |
| **Ortalama Gecikme (Latency)** | 3.2487 ms | **0.4315 ms** | 🏆 **Annoy** (Yaklaşık 7.5 kat daha hızlı) |
| **P99 Gecikme (En Kötü Senaryo)** | 7.1974 ms | **2.0092 ms** | 🏆 **Annoy** (Canlı sistemler için çok daha kararlı) |
| **Katalog Kapsaması (Coverage)** | **%2.79** (476 Ürün) | %2.76 (471 Ürün) | 🤝 **Berabere** (Annoy hız kazanırken neredeyse hiç bilgi kaybetmedi) |

### 🔍 Niteliksel Sonuç Analizi (Örnek Çıktı)

`Skyrim VR - PlayStation 4` ürünü aratıldığında algoritmaların seyreltilmiş veri havuzundaki davranışları ve performans metrikleri şu şekildedir:

*   **FAISS (Doğruluk ve Geniş Ekosistem Odaklı):** 
    *   **Performans:** Ortalama **2.8899 ms** hız (P99: **4.6891 ms**) ve **%2.79** katalog kapsaması sunmuştur.
    *   **Öneri Davranışı:** Nokta atışı oyun serilerinin yanı sıra, oyuncu ekosistemine ait yan aksesuarları ve donanımları da üst sıraya taşımıştır. Örneğin; 1. sıradan *GIM RGB Oyuncu Mouse Pad*'ini ve 4. sıradan *PlayStation VR - Iron Man Bundle* donanımını önermiştir. *Elder Scrolls IV* ek paketleri ve *D&D Online* ile oyun dikeyini korusa da sepet tamamlayıcı fiziksel ürünlere de yönelmiştir.

*   **Annoy (Hız ve Niş Seri Odaklı):** 
    *   **Performans:** Yaklaşıksal ağaç yapısı sayesinde ortalama **0.4701 ms** hıza ulaşarak FAISS'ten yaklaşık **6 kat daha hızlı** yanıt vermiştir. Çeşitlilikte ise **%2.76** kapsama oranıyla FAISS ile neredeyse kafa kafaya yarışmıştır.
    *   **Öneri Davranışı:** Doğrudan oyun serisine, hikaye evrenine ve aynı geliştiriciye (Bethesda) sadık kalmıştır. Donanım veya aksesuar yerine *Skyrim DLC'leri (Dragonborn, Dawnguard)*, *Oblivion* ve *Fallout 3* gibi tamamen aynı türdeki dijital/fiziksel oyun içeriklerini listelemiştir.

**Özet Değerlendirme:** FAISS, "VR Oyuncusu" profiline donanım ve aksesuar odaklı daha geniş bir sepet alternatifi sunarken; Annoy, doğrudan "Skyrim/RPG Sever" profiline hitap ederek oyun serisinin derinliklerine inen daha niş dijital içerik önerileri üretmiştir.


---

## 📂 Proje Yapısı

```text
├── src/
│   ├── __init__.py
│   ├── model.py                   # Matris ve SVD embedding üretim fonksiyonları
│   ├── indexer.py                 # FAISS ve Annoy indeksleme süreçleri
│   └── evaluator.py               # Latency ve Coverage ölçen test sınıfı
├── app.py                         # Canlı Streamlit web uygulaması arayüzü
├── requirements.txt               # Gerekli kütüphaneler (faiss-cpu, annoy, streamlit vb.)
└── README.md                      # Proje dökümantasyonu
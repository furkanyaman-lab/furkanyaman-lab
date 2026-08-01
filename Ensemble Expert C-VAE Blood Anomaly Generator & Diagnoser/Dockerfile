# 1. Adım: Resmi Python imajını temel al (Hafif ve stabil olması için slim versiyon)
FROM python:3.10-slim

# 2. Adım: İşletim sistemi seviyesinde gereken temel paketleri kur (Derin öğrenme kütüphaneleri için gerekebilir)
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# 3. Adım: Konteyner içinde projemizin yaşayacağı klasörü oluştur ve oraya geç
WORKDIR /app

# 4. Adım: Önce requirements.txt dosyasını içeri kopyala (Docker'ın cache mekanizması hızlı çalışsın diye)
COPY requirements.txt .

# 5. Adım: Gerekli Python kütüphanelerini kur
RUN pip install --no-cache-dir -r requirements.txt

# 6. Adım: Projedeki tüm kodları ve klasörleri (src, data, models vb.) konteyner içine kopyala
COPY . .

# 7. Adım: Konteyner ayağa kalktığında varsayılan olarak hangi kod çalışsın?
CMD ["python", "src/train.py"]
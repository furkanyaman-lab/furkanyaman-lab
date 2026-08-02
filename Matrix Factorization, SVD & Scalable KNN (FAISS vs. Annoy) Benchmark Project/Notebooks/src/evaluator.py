import time
import numpy as np

class RecommenderEvaluator:
    def __init__(self, df_final, item_to_code, item_mapping):
        self.df_final = df_final
        self.item_to_code = item_to_code
        self.item_mapping = item_mapping
        self.total_unique_items = len(item_mapping)

    def calculate_coverage(self, recommend_function, sample_size=100, top_k=5):
        """Sistemin katalogdaki ürünlerin yüzde kaçını önerebildiğini (Catalog Coverage) ölçer"""
        print(f"📊 Kapsama Oranı (Coverage) hesaplanıyor ({sample_size} rastgele oyun için)...")
        
        # Rastgele test oyunları seçelim
        all_asins = list(self.item_to_code.keys())
        np.random.seed(42)
        sample_asins = np.random.choice(all_asins, size=min(sample_size, len(all_asins)), replace=False)
        
        recommended_set = set()
        
        for asin in sample_asins:
            try:
                # Öneri fonksiyonunu çağır (fonksiyonun sadece ASIN listesi döndürdüğünden emin olmalıyız)
                preds = recommend_function(asin, top_k=top_k)
                if preds:
                    recommended_set.update(preds)
            except Exception:
                continue
                
        coverage_ratio = (len(recommended_set) / self.total_unique_items) * 100
        print(f"✅ Tamamlandı. Benzersiz Önerilen Ürün: {len(recommended_set)} / Toplam: {self.total_unique_items}")
        print(f"📈 Katalog Kapsama Oranı: %{coverage_ratio:.2f}\n")
        return coverage_ratio

    def benchmark_latency(self, recommend_function, sample_size=200):
        """Sistemin ortalama yanıt süresini (Hız / Latency) milisaniye cinsinden ölçer"""
        print(f"⏱️ Ortalama gecikme süresi hesaplanıyor ({sample_size} sorgu için)...")
        
        all_asins = list(self.item_to_code.keys())
        sample_asins = np.random.choice(all_asins, size=min(sample_size, len(all_asins)), replace=False)
        
        latencies = []
        
        for asin in sample_asins:
            start_time = time.time()
            _ = recommend_function(asin, top_k=5)
            end_time = time.time()
            latencies.append((end_time - start_time) * 1000) # Milisaniye
            
        avg_latency = np.mean(latencies)
        p99_latency = np.percentile(latencies, 99) # En yavaş %1'lik kısmın hızı (Prodüksiyon için çok önemlidir)
        
        print(f"⚡ Ortalama Süre: {avg_latency:.4f} ms")
        print(f"🔴 P99 (En Kötü Senaryo): {p99_latency:.4f} ms\n")
        return avg_latency, p99_latency
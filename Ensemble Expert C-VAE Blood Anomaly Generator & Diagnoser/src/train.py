# src/train.py
import torch
import torch.optim as optim
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from src.config import config
from src.architectures import ConditionalVAE, vae_loss_fn
from src.dataset import ExpertDataset, DataLoader, load_kaggle_data

def train_all_experts():
    os.makedirs(config.MODEL_CHECKPOINT_DIR, exist_ok=True)
    os.makedirs(config.MODEL_PRODUCTION_DIR, exist_ok=True)
    
    raw_df = load_kaggle_data()
    
    # Tüm patolojiler 1 etiketinde toplandıysa, veriyi morfolojik/tıbbi kurallarla uzmanlara dağıtıyoruz
    train_df, val_df = train_test_split(
        raw_df, 
        test_size=0.2, 
        random_state=42, 
        stratify=raw_df['anomaly_label'] if 'anomaly_label' in raw_df.columns else None
    )
    
    # Her uzman için tıbbi kuralları tanımlayalım
    for anomaly_id in [1, 2, 3]:
        print(f"\n" + "="*50)
        print(f" > BİYOLOJİK UZMAN MODEL {anomaly_id} HAZIRLANIYOR")
        print("="*50)
        
        # Sağlıklı havuzunu ayır (anomaly_label == 0)
        train_healthy = train_df[train_df['anomaly_label'] == 0].copy()
        val_healthy = val_df[val_df['anomaly_label'] == 0].copy()
        
        # Patolojik havuzu ayır (anomaly_label == 1 veya 0 dışındakiler)
        train_anomaly_pool = train_df[train_df['anomaly_label'] != 0].copy()
        val_anomaly_pool = val_df[val_df['anomaly_label'] != 0].copy()
        
        # Biyolojik kurallara göre patolojik havuzdan dinamik quantile ile veri çekme
        if anomaly_id == 1:
            # Uzman 1: Akut Enfeksiyon (Yüksek WBC - Üst %25'lik dilim)
            wbc_threshold = train_anomaly_pool['wbc_count_per_ul'].quantile(0.75)
            train_target = train_anomaly_pool[train_anomaly_pool['wbc_count_per_ul'] >= wbc_threshold].copy()
            val_target = val_anomaly_pool[val_anomaly_pool['wbc_count_per_ul'] >= wbc_threshold].copy()
        elif anomaly_id == 2:
            # Uzman 2: Lösemi Profili (Veri setindeki EN YÜKSEK %10'luk WBC grubu)
            wbc_extreme = train_anomaly_pool['wbc_count_per_ul'].quantile(0.90)
            train_target = train_anomaly_pool[train_anomaly_pool['wbc_count_per_ul'] >= wbc_extreme].copy()
            val_target = val_anomaly_pool[val_anomaly_pool['wbc_count_per_ul'] >= wbc_extreme].copy()
        elif anomaly_id == 3:
            # Uzman 3: Trombositopeni (En düşük %25'lik Platelet grubu)
            plt_threshold = train_anomaly_pool['platelet_count_per_ul'].quantile(0.25)
            train_target = train_anomaly_pool[train_anomaly_pool['platelet_count_per_ul'] <= plt_threshold].copy()
            val_target = val_anomaly_pool[val_anomaly_pool['platelet_count_per_ul'] <= plt_threshold].copy()
            
        # Eğer ilgili biyolojik kurala uyan veri havuzda çok azsa emniyet için havuzun tamamını verelim
        if len(train_target) < 5:
            print(f"[!] Uyarı: Kurallı veri yetersiz. Sınıf {anomaly_id} için tüm patoloji havuzu atanıyor.")
            train_target = train_anomaly_pool.copy()
            val_target = val_anomaly_pool.copy()
            
        # Sağlıklı ve hedeflenen patolojik veriyi birleştir
        train_target['inner_label'] = 1
        train_healthy['inner_label'] = 0
        df_train_expert = pd.concat([train_healthy, train_target]).reset_index(drop=True)
        
        val_target['inner_label'] = 1
        val_healthy['inner_label'] = 0
        df_val_expert = pd.concat([val_healthy, val_target]).reset_index(drop=True)
        
        # OVERSAMPLING: Sınıfları tam eşitle
        df_healthy_part = df_train_expert[df_train_expert['inner_label'] == 0]
        df_anomaly_part = df_train_expert[df_train_expert['inner_label'] == 1]
        
        df_anomaly_oversampled = df_anomaly_part.sample(len(df_healthy_part), replace=True, random_state=42)
        df_balanced = pd.concat([df_healthy_part, df_anomaly_oversampled]).sample(frac=1.0, random_state=42).reset_index(drop=True)
        
        # Dataset nesnelerini el yapımı (manual) olarak besle
        base_train_dataset = ExpertDataset(train_df, target_anomaly=1, is_train=True) # Meta_ranges alsın diye sahte çağrı
        base_train_dataset.df = df_balanced.drop(columns=['inner_label'])
        base_train_dataset.labels = df_balanced['inner_label'].values
        
        val_dataset = ExpertDataset(val_df, target_anomaly=1, is_train=False)
        val_dataset.df = df_val_expert.drop(columns=['inner_label'])
        val_dataset.labels = df_val_expert['inner_label'].values
        
        # On-the-fly normalizasyon düzeltmesi
        for col in config.FEATURES:
            f_min = base_train_dataset.meta_ranges[col]["min"]
            f_max = base_train_dataset.meta_ranges[col]["max"]
            denom = f_max - f_min if (f_max - f_min) > 0 else 1e-8
            base_train_dataset.df[col] = ((base_train_dataset.df[col] - f_min) / denom).clip(0.0, 1.0)
            val_dataset.df[col] = ((val_dataset.df[col] - f_min) / denom).clip(0.0, 1.0)
            
        train_loader = DataLoader(base_train_dataset, batch_size=config.BATCH_SIZE, shuffle=True, drop_last=True)
        val_loader = DataLoader(val_dataset, batch_size=config.BATCH_SIZE, shuffle=False)
        
        device = torch.device(config.DEVICE)
        model = ConditionalVAE(
            feature_dim=len(config.FEATURES),
            num_classes=config.NUM_CLASSES,
            latent_dim=config.LATENT_DIM,
            hidden_dims=config.HIDDEN_DIMS
        ).to(device)
        
        optimizer = optim.Adam(model.parameters(), lr=config.LEARNING_RATE)
        best_val_loss = float('inf')
        
        for epoch in range(1, config.EPOCHS + 1):
            current_beta = min(config.BETA, config.BETA * (epoch / 40))
            
            model.train()
            train_loss, train_rec, train_kl = 0.0, 0.0, 0.0
            for batch_x, batch_c, _ in train_loader:
                batch_x, batch_c = batch_x.to(device), batch_c.to(device)
                optimizer.zero_grad()
                
                x_recon, mu, logvar = model(batch_x, batch_c)
                loss, rec, kl = vae_loss_fn(x_recon, batch_x, mu, logvar, beta=current_beta)
                
                loss.backward()
                optimizer.step()
                
                train_loss += loss.item() * batch_x.size(0)
                train_rec += rec.item() * batch_x.size(0)
                train_kl += kl.item() * batch_x.size(0)
                
            model.eval()
            val_loss = 0.0
            with torch.no_grad():
                for batch_x, batch_c, _ in val_loader:
                    batch_x, batch_c = batch_x.to(device), batch_c.to(device)
                    x_recon, mu, logvar = model(batch_x, batch_c)
                    loss, _, _ = vae_loss_fn(x_recon, batch_x, mu, logvar, beta=current_beta)
                    val_loss += loss.item() * batch_x.size(0)
            
            avg_val_loss = val_loss / len(val_dataset) if len(val_dataset) > 0 else val_loss
            
            # Checkpoint Kaydı
            checkpoint_state = {
                'epoch': epoch,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'val_loss': avg_val_loss,
                'beta': current_beta
            }
            torch.save(checkpoint_state, os.path.join(config.MODEL_CHECKPOINT_DIR, f"expert_{anomaly_id}_checkpoint.pt"))
            
            if epoch == 1 or epoch % 50 == 0 or epoch == config.EPOCHS:
                print(f"Epoch [{epoch}/{config.EPOCHS}] | Val Loss: {avg_val_loss:.4f} | Rec: {train_rec/len(base_train_dataset):.4f} | KL: {train_kl/len(base_train_dataset):.4f}")
                
            if avg_val_loss < best_val_loss:
                best_val_loss = avg_val_loss
                torch.save(model.state_dict(), os.path.join(config.MODEL_PRODUCTION_DIR, f"expert_cvae_{anomaly_id}.pt"))
                
        print(f"[BAŞARILI] Kurallı Uzman {anomaly_id} Kilitlendi. En İyi Hata: {best_val_loss:.4f}")

if __name__ == "__main__":
    train_all_experts()
# src/architectures.py
import torch
import torch.nn as nn
import torch.nn.functional as F

class InjectionDecoder(nn.Module):
    """Her katmanda koşul (condition) enjekte eden Decoder"""
    def __init__(self, latent_dim: int, num_classes: int, hidden_dims: list, feature_dim: int):
        super().__init__()
        
        # Katman 1: Latent + Condition -> Hidden 1
        self.fc1 = nn.Linear(latent_dim + num_classes, hidden_dims[-1])
        # Katman 2: Hidden 1 + Condition -> Hidden 2
        self.fc2 = nn.Linear(hidden_dims[-1] + num_classes, hidden_dims[0])
        # Katman 3: Hidden 2 + Condition -> Feature Dim
        self.fc_out = nn.Linear(hidden_dims[0] + num_classes, feature_dim)
        
    def forward(self, z, c):
        x = torch.cat([z, c], dim=-1)
        x = F.relu(self.fc1(x))
        
        x = torch.cat([x, c], dim=-1)
        x = F.relu(self.fc2(x))
        
        x = torch.cat([x, c], dim=-1)

        return self.fc_out(x)

# Modelin Kalbi: Koşullu Varyasyonel Otomatik Kodlayıcı (CVAE), geleneksel bir VAE'nin veri üretme yeteneğini (ek özellikler, etiketler veya metin gibi koşullandırma değişkenleriyle) yönlendirmenizi sağlayan mimaridir. Bu sayede model, rastgele veri üretmek yerine belirli bir sınıfa ait spesifik çıktılar oluşturabilir. Projemizde hem anomali tespiti hem de öğrenilen pattern'e göre profil oluşturma yaptğımız için tercihimiz CVAE oldu.

class ConditionalVAE(nn.Module):
    def __init__(self, feature_dim: int, num_classes: int, latent_dim: int, hidden_dims: list):
        super().__init__()
        self.num_classes = num_classes
        
        # Encoder
        self.fc_in = nn.Linear(feature_dim + num_classes, hidden_dims[0])
        self.fc_hid = nn.Linear(hidden_dims[0], hidden_dims[-1])
        self.fc_mu = nn.Linear(hidden_dims[-1], latent_dim)
        self.fc_logvar = nn.Linear(hidden_dims[-1], latent_dim)
        
        # Decoder
        self.decoder = InjectionDecoder(latent_dim, num_classes, hidden_dims, feature_dim)
        
    def encode(self, x, c):
        inputs = torch.cat([x, c], dim=-1)
        h = F.relu(self.fc_in(inputs))
        h = F.relu(self.fc_hid(h))
        return self.fc_mu(h), self.fc_logvar(h)
        
    def reparameterize(self, mu, logvar):
        std = torch.exp(0.5 * logvar)
        eps = torch.randn_like(std)
        return mu + eps * std
        
    def decode(self, z, c):
        return self.decoder(z, c)
        
    def forward(self, x, c):
        mu, logvar = self.encode(x, c)
        z = self.reparameterize(mu, logvar)
        return self.decode(z, c), mu, logvar

def vae_loss_fn(x_recon, x, mu, logvar, beta=0.1):
    # İkili çapraz entropi yerine MSE, normalizasyon sonrası daha kararlıdır
    recon_loss = F.mse_loss(x_recon, x, reduction='mean')
    kl_loss = -0.5 * torch.mean(1 + logvar - mu.pow(2) - logvar.exp())
    total_loss = recon_loss + beta * kl_loss
    return total_loss, recon_loss, kl_loss
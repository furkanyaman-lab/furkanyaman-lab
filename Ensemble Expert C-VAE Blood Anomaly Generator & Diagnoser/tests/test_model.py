import torch
import pytest
from src.architectures import SimpleCNN

def test_model_forward_pass():
    """Modelin girdi alıp hata vermeden çıktı ürettiğini doğrular"""
    num_classes = 2
    model = SimpleCNN(num_classes=num_classes)
    
    # Sahte bir görüntü paketi oluşturuyoruz: [Batch=2, Channel=3, H=64, W=64]
    dummy_input = torch.randn(2, 3, 64, 64)
    
    # Modeli çalıştır (Hata fırlatmaması gerekir)
    try:
        output = model(dummy_input)
    except Exception as e:
        pytest.fail(f"Model forward pass sırasında çöktü! Hata: {e}")
        
    # Çıktı boyutu [Batch Size, Sınıf Sayısı] olmalı, yani [2, 2]
    assert output.shape == (2, num_classes)
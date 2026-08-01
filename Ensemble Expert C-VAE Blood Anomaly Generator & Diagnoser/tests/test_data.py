import pytest
import torch
from src.dataset import get_data_loaders
from src import config

def test_data_loaders_output_shape():
    """Veri setinden gelen paketlerin boyutlarını doğrular"""
    # Test ortamında gerçek veri yoksa testi atlamak için mock/dummy veri mantığı kurulabilir,
    # Ancak ideal senaryoda küçük bir test verisiyle çalıştırılır.
    try:
        train_loader, _ = get_data_loaders()
        images, labels = next(iter(train_loader))
        
        # Beklenen Boyut: [Batch Size, Kanallar (RGB=3), Yükseklik, Genişlik]
        assert images.shape == (config.BATCH_SIZE, 3, config.IMAGE_SIZE[0], config.IMAGE_SIZE[1])
        # Etiket boyutu Batch Size ile aynı olmalı
        assert labels.shape[0] == config.BATCH_SIZE
    except FileNotFoundError:
        pytest.skip("Veri klasörü boş olduğundan test atlandı.")

def test_data_types():
    """Girdilerin tensör (Tensor) tipinde olduğunu doğrular"""
    try:
        train_loader, _ = get_data_loaders()
        images, labels = next(iter(train_loader))
        
        assert isinstance(images, torch.Tensor)
        assert isinstance(labels, torch.Tensor)
    except FileNotFoundError:
        pytest.skip("Veri klasörü boş olduğundan test atlandı.")
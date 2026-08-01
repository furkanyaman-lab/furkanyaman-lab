# src/config.py
import torch
import os
from dataclasses import dataclass, field
from typing import List, Dict

@dataclass
class Config:
    BASE_DIR: str = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DATA_DIR: str = os.path.join(BASE_DIR, "data")
    PROCESSED_DATA_DIR: str = os.path.join(DATA_DIR, "processed")

    MODEL_CHECKPOINT_DIR: str = os.path.join(BASE_DIR, "models", "checkpoints")
    MODEL_PRODUCTION_DIR: str = os.path.join(BASE_DIR, "models", "production")
    
    DEVICE: str = "cuda" if torch.cuda.is_available() else "cpu"
    
    FEATURES: List[str] = field(default_factory=lambda: [
        "cell_diameter_um", "nucleus_area_pct", "chromatin_density", 
        "cytoplasm_ratio", "circularity", "eccentricity", 
        "granularity_score", "lobularity_score", "membrane_smoothness",
        "cell_area_px", "perimeter_px",
        "mean_r", "mean_g", "mean_b", "stain_intensity",
        "wbc_count_per_ul", "rbc_count_millions_per_ul", "hemoglobin_g_dl", 
        "hematocrit_pct", "platelet_count_per_ul", "mcv_fl", "mchc_g_dl"
    ])
    
    # 0: Sağlıklı, 1: Anomali (Enfeksiyon, Lösemi ya da Trombositopeni)
    
    NUM_CLASSES: int = 2 
    LATENT_DIM: int = 8  
    HIDDEN_DIMS: List[int] = field(default_factory=lambda: [64, 32])
    
    EPOCHS: int = 150
    BATCH_SIZE: int = 32
    LEARNING_RATE: float = 1e-3
    BETA: float = 0.2
    
config = Config()
import pandas as pd
import numpy as np

def clean_data(df_input):
    df = df_input.copy()
    # Örnek filtreleme sınırları (Değerleri veri boyutuna göre güncelleyebiliriz)
    min_user_ratings = 5
    min_item_ratings = 10

    # Kullanıcı filtreleme
    user_counts = df['user_id'].value_counts()
    active_users = user_counts[user_counts >= min_user_ratings].index
    df_filtered = df[df['user_id'].isin(active_users)]

    # Oyun filtreleme
    item_counts = df_filtered['parent_asin'].value_counts()
    popular_items = item_counts[item_counts >= min_item_ratings].index
    df_final = df_filtered[df_filtered['parent_asin'].isin(popular_items)]

    print(f"Orijinal Satır Sayısı: {df.shape[0]}")
    print(f"Filtrelenmiş Satır Sayısı: {df_final.shape[0]}")
    print(f"Benzersiz Kullanıcı: {df_final['user_id'].nunique()}")
    print(f"Benzersiz Oyun: {df_final['parent_asin'].nunique()}")
    
    return df_final


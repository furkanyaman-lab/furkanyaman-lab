
from src.data_loader import load_data

def clean_data(df):
    
    cdf = df.copy()
    
    target_col = "outcome_binary"
    
    features = [
    "year",
    "proc_type",
    "division",
    "division_type",
    "n_judges",
    "language",
    "area_general",
    "area_intermediate",
    "area_detailed",
    "topic",
    "issue",
    "source_canton",
    "proc_duration",
    "app_class",
    "app_represented",
    "resp_class",
    "resp_represented"]
    
    keep_cols = [target_col] + features
    
    clean_df = cdf[keep_cols]
    
    return clean_df

def clean_NaN(df):
    
    cdf = df.copy()
    
    cdf = cdf.dropna(subset=["outcome_binary"])
    
    categorical_cols = [
    "area_general",
    "area_intermediate",
    "area_detailed",
    "topic",
    "issue",
    "source_canton",
    "app_class",
    "app_represented",
    "resp_class",
    "resp_represented"]

    for col in categorical_cols:
        cdf[col] = cdf[col].fillna("Unknown")
        
    cdf["n_judges"] = cdf["n_judges"].fillna(
        cdf["n_judges"].median()
    )


    cdf["proc_duration"] = cdf["proc_duration"].fillna(
        cdf["proc_duration"].median())
    
    return cdf 
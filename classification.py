import pandas as pd

def orbit_region(alt_km: float) -> str:
    if alt_km < 2000: return 'LEO'
    elif alt_km < 35786: return 'MEO'
    else: return 'GEO'

def classify_orbit(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df['region'] = df['altitude_km'].apply(orbit_region)
    return df

def size_category(df: pd.DataFrame, bins=(0.01, 0.1, 1.0, 10.0)) -> pd.DataFrame:
    labels = ['tiny', 'small', 'medium']
    df = df.copy()
    df['size_cat'] = pd.cut(df['size_m'], bins=bins, labels=labels)
    return df
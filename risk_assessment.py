import pandas as pd

def collision_risk(df: pd.DataFrame, cross_section_factor=1e-6) -> pd.DataFrame:
    df = df.copy()
    df['risk_score'] = (df['size_m'] ** 2) * df['velocity_km_s'] *10
    return df

def high_risk_zones(df: pd.DataFrame, threshold=1e-4) -> pd.DataFrame:
    return df[df['risk_score'] > threshold].copy()
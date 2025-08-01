import pandas as pd

def load_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    return df

def filter_debris(df: pd.DataFrame, alt_range=(160, 2000), size_min=0.01) -> pd.DataFrame:
    mask = (
        df['altitude_km'].between(*alt_range) &
        (df['size_m'] >= size_min)
    )
    return df.loc[mask].reset_index(drop=True)
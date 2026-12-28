import pandas as pd

def string_columns(df):
    return [c for c in df.columns if df[c].dtype == object]

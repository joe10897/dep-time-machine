import pandas as pd
from pandas.api.types import is_string_dtype
def string_columns(df):
    return [c for c in df.columns if is_string_dtype(df[c].dtype)]

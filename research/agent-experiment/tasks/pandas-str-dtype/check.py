import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd
from code import string_columns
df = pd.DataFrame({"name": ["a", "b"], "age": [1, 2]})
assert string_columns(df) == ["name"], string_columns(df)
print("PASS")

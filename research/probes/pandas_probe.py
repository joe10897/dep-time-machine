"""Probe: pandas behaviour across eras (offline, deterministic).

Note: the 2021 era pins pandas 2.1.3, the oldest release with CPython
3.12 wheels (verified via the PyPI JSON API); true 2021 releases
(1.3.x) cannot install on Python 3.12.
"""
import io

import pandas as pd

df = pd.DataFrame(
    {
        "name": ["ada", "bo", "cy", "ada"],
        "score": [10.0, 20.0, None, 40.0],
        "count": [1, 2, 3, 4],
    }
)

# 1. dtype inference (string dtype default changed in pandas 3.0)
print("dtypes:", {c: str(t) for c, t in df.dtypes.items()})
print("frame repr:")
print(df.to_string(index=False))

# 2. groupby aggregation over mixed types
try:
    grouped = df.groupby("name").mean()
    print("groupby mean:")
    print(grouped.round(4).to_string())
except Exception as exc:
    print("groupby mean raises:", type(exc).__name__, str(exc)[:90])

# 3. value_counts ordering and NaN handling
print("value_counts:", df["name"].value_counts().to_dict())
print("score value_counts dropna=False:", df["score"].value_counts(dropna=False).to_dict())

# 4. fillna / replace downcasting behaviour
filled = df["score"].fillna(0)
print("fillna dtype:", filled.dtype, "values:", filled.tolist())
replaced = pd.Series([1.0, 2.0]).replace(1.0, 5)
print("replace dtype:", replaced.dtype, "values:", replaced.tolist())

# 5. read_csv inference
csv = "a,b,c\n1,hello,2024-01-02\n2,,2024-01-03\n"
parsed = pd.read_csv(io.StringIO(csv))
print("csv dtypes:", {c: str(t) for c, t in parsed.dtypes.items()})
print("csv values:", parsed.values.tolist())

# 6. datetime parsing and freq aliases
print("to_datetime:", pd.to_datetime(["2024-01-02", "2024-02-03"]).strftime("%Y-%m-%d").tolist())
try:
    rng = pd.date_range("2024-01-01", periods=3, freq="M")
    print("date_range M:", rng.strftime("%Y-%m-%d").tolist())
except Exception as exc:
    print("date_range M raises:", type(exc).__name__, str(exc)[:90])

# 7. removed / renamed APIs
try:
    out = df.append(df.iloc[[0]])
    print("append rows:", len(out))
except Exception as exc:
    print("append raises:", type(exc).__name__, str(exc)[:90])
try:
    mapped = df[["count"]].applymap(lambda v: v * 2)
    print("applymap values:", mapped["count"].tolist())
except Exception as exc:
    print("applymap raises:", type(exc).__name__, str(exc)[:90])

# 8. error paths
try:
    df["missing"]
except Exception as exc:
    print("missing column error:", type(exc).__name__, str(exc)[:90])
try:
    df.loc[99]
except Exception as exc:
    print("missing label error:", type(exc).__name__, str(exc)[:90])
try:
    pd.concat([df, pd.DataFrame(columns=df.columns)])
    print("concat empty ok")
except Exception as exc:
    print("concat empty raises:", type(exc).__name__, str(exc)[:90])

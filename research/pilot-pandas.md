# dep-time-machine report

Snippet: `research/probes/pandas_probe.py`  ·  Eras: `research/probes/eras_pandas.json`

# dep-time-machine results

## Summary

Era                              | Exit | Stdout   | Stderr  | Warnings | Time  | Installed    
-------------------------------- | ---- | -------- | ------- | -------- | ----- | -------------
2021 (pandas 2.1 (oldest cp312)) | 0    | 26 lines | 4 lines | 2        | 1.91s | pandas==2.1.3
2024 (pandas 2.2)                | 0    | 26 lines | 6 lines | 3        | 1.28s | pandas==2.2.3
2026 (pandas 3.1)                | 0    | 26 lines | 0 lines | 0        | 0.6s  | pandas==3.1.2

## Warnings

- 2021 (pandas 2.1 (oldest cp312)): 2 warning(s) (FutureWarning x2)
  - FutureWarning: DataFrame.applymap has been deprecated. Use DataFrame.map instead.
  - FutureWarning: The behavior of DataFrame concatenation with empty or all-NA entries is deprecated. In a future version, this will no longer exclude empt...
- 2024 (pandas 2.2): 3 warning(s) (FutureWarning x3)
  - FutureWarning: 'M' is deprecated and will be removed in a future version, please use 'ME' instead.
  - FutureWarning: DataFrame.applymap has been deprecated. Use DataFrame.map instead.
  - FutureWarning: The behavior of DataFrame concatenation with empty or all-NA entries is deprecated. In a future version, this will no longer exclude empt...
- 2026 (pandas 3.1): no warnings
- New in 2024 (pandas 2.2): FutureWarning: 'M' is deprecated and will be removed in a future version, please use 'ME' instead.
- Gone in 2026 (pandas 3.1): FutureWarning: 'M' is deprecated and will be removed in a future version, please use 'ME' instead.
- Gone in 2026 (pandas 3.1): FutureWarning: DataFrame.applymap has been deprecated. Use DataFrame.map instead.
- Gone in 2026 (pandas 3.1): FutureWarning: The behavior of DataFrame concatenation with empty or all-NA entries is deprecated. In a future version, this will no longer exclude empty o

## 2021 (pandas 2.1 (oldest cp312))

Exit code: 0  |  1.91s  |  pandas==2.1.3

### stdout
```
dtypes: {'name': 'object', 'score': 'float64', 'count': 'int64'}
frame repr:
name  score  count
 ada   10.0      1
  bo   20.0      2
  cy    NaN      3
 ada   40.0      4
groupby mean:
      score  count
name              
ada    25.0    2.5
bo     20.0    2.0
cy      NaN    3.0
value_counts: {'ada': 2, 'bo': 1, 'cy': 1}
score value_counts dropna=False: {10.0: 1, 20.0: 1, nan: 1, 40.0: 1}
fillna dtype: float64 values: [10.0, 20.0, 0.0, 40.0]
replace dtype: float64 values: [5.0, 2.0]
csv dtypes: {'a': 'int64', 'b': 'object', 'c': 'object'}
csv values: [[1, 'hello', '2024-01-02'], [2, nan, '2024-01-03']]
to_datetime: ['2024-01-02', '2024-02-03']
date_range M: ['2024-01-31', '2024-02-29', '2024-03-31']
append raises: AttributeError 'DataFrame' object has no attribute 'append'
applymap values: [2, 4, 6, 8]
missing column error: KeyError 'missing'
missing label error: KeyError 99
concat empty ok
```

### stderr
```
/home/hatch/workspace/proactivity/dep-time-machine/research/probes/pandas_probe.py:63: FutureWarning: DataFrame.applymap has been deprecated. Use DataFrame.map instead.
  mapped = df[["count"]].applymap(lambda v: v * 2)
/home/hatch/workspace/proactivity/dep-time-machine/research/probes/pandas_probe.py:78: FutureWarning: The behavior of DataFrame concatenation with empty or all-NA entries is deprecated. In a future version, this will no longer exclude empty or all-NA columns when determining the result dtypes. To retain the old behavior, exclude the relevant entries before the concat operation.
  pd.concat([df, pd.DataFrame(columns=df.columns)])
```

## 2024 (pandas 2.2)

Exit code: 0  |  1.28s  |  pandas==2.2.3

### stdout
```
dtypes: {'name': 'object', 'score': 'float64', 'count': 'int64'}
frame repr:
name  score  count
 ada   10.0      1
  bo   20.0      2
  cy    NaN      3
 ada   40.0      4
groupby mean:
      score  count
name              
ada    25.0    2.5
bo     20.0    2.0
cy      NaN    3.0
value_counts: {'ada': 2, 'bo': 1, 'cy': 1}
score value_counts dropna=False: {10.0: 1, 20.0: 1, nan: 1, 40.0: 1}
fillna dtype: float64 values: [10.0, 20.0, 0.0, 40.0]
replace dtype: float64 values: [5.0, 2.0]
csv dtypes: {'a': 'int64', 'b': 'object', 'c': 'object'}
csv values: [[1, 'hello', '2024-01-02'], [2, nan, '2024-01-03']]
to_datetime: ['2024-01-02', '2024-02-03']
date_range M: ['2024-01-31', '2024-02-29', '2024-03-31']
append raises: AttributeError 'DataFrame' object has no attribute 'append'
applymap values: [2, 4, 6, 8]
missing column error: KeyError 'missing'
missing label error: KeyError 99
concat empty ok
```

### stderr
```
/home/hatch/workspace/proactivity/dep-time-machine/research/probes/pandas_probe.py:51: FutureWarning: 'M' is deprecated and will be removed in a future version, please use 'ME' instead.
  rng = pd.date_range("2024-01-01", periods=3, freq="M")
/home/hatch/workspace/proactivity/dep-time-machine/research/probes/pandas_probe.py:63: FutureWarning: DataFrame.applymap has been deprecated. Use DataFrame.map instead.
  mapped = df[["count"]].applymap(lambda v: v * 2)
/home/hatch/workspace/proactivity/dep-time-machine/research/probes/pandas_probe.py:78: FutureWarning: The behavior of DataFrame concatenation with empty or all-NA entries is deprecated. In a future version, this will no longer exclude empty or all-NA columns when determining the result dtypes. To retain the old behavior, exclude the relevant entries before the concat operation.
  pd.concat([df, pd.DataFrame(columns=df.columns)])
```

## 2026 (pandas 3.1)

Exit code: 0  |  0.6s  |  pandas==3.1.2

### stdout
```
dtypes: {'name': 'str', 'score': 'float64', 'count': 'int64'}
frame repr:
name  score  count
 ada   10.0      1
  bo   20.0      2
  cy    NaN      3
 ada   40.0      4
groupby mean:
      score  count
name              
ada    25.0    2.5
bo     20.0    2.0
cy      NaN    3.0
value_counts: {'ada': 2, 'bo': 1, 'cy': 1}
score value_counts dropna=False: {10.0: 1, 20.0: 1, nan: 1, 40.0: 1}
fillna dtype: float64 values: [10.0, 20.0, 0.0, 40.0]
replace dtype: float64 values: [5.0, 2.0]
csv dtypes: {'a': 'int64', 'b': 'str', 'c': 'str'}
csv values: [[1, 'hello', '2024-01-02'], [2, nan, '2024-01-03']]
to_datetime: ['2024-01-02', '2024-02-03']
date_range M raises: ValueError Invalid frequency: M. Failed to parse with error message: ValueError("'M' is no longer sup
append raises: AttributeError 'DataFrame' object has no attribute 'append'
applymap raises: AttributeError 'DataFrame' object has no attribute 'applymap'
missing column error: KeyError 'missing'
missing label error: KeyError 99
concat empty ok
```

## Diffs (consecutive eras)

--- stdout: 2021 (pandas 2.1 (oldest cp312)) → 2024 (pandas 2.2): identical ---

--- stderr: 2021 (pandas 2.1 (oldest cp312)) → 2024 (pandas 2.2) ---
--- 2021 (pandas 2.1 (oldest cp312)) stderr
+++ 2024 (pandas 2.2) stderr
@@ -1,3 +1,5 @@
+<path>:51: FutureWarning: 'M' is deprecated and will be removed in a future version, please use 'ME' instead.
+  rng = pd.date_range("2024-01-01", periods=3, freq="M")
 <path>:63: FutureWarning: DataFrame.applymap has been deprecated. Use DataFrame.map instead.
   mapped = df[["count"]].applymap(lambda v: v * 2)
 <path>:78: FutureWarning: The behavior of DataFrame concatenation with empty or all-NA entries is deprecated. In a future version, this will no longer exclude empty or all-NA columns when determining the result dtypes. To retain the old behavior, exclude the relevant entries before the concat operation.

--- stdout: 2024 (pandas 2.2) → 2026 (pandas 3.1) ---
--- 2024 (pandas 2.2) stdout
+++ 2026 (pandas 3.1) stdout
@@ -1,4 +1,4 @@
-dtypes: {'name': 'object', 'score': 'float64', 'count': 'int64'}
+dtypes: {'name': 'str', 'score': 'float64', 'count': 'int64'}
 frame repr:
 name  score  count
  ada   10.0      1
@@ -15,12 +15,12 @@
 score value_counts dropna=False: {10.0: 1, 20.0: 1, nan: 1, 40.0: 1}
 fillna dtype: float64 values: [10.0, 20.0, 0.0, 40.0]
 replace dtype: float64 values: [5.0, 2.0]
-csv dtypes: {'a': 'int64', 'b': 'object', 'c': 'object'}
+csv dtypes: {'a': 'int64', 'b': 'str', 'c': 'str'}
 csv values: [[1, 'hello', '2024-01-02'], [2, nan, '2024-01-03']]
 to_datetime: ['2024-01-02', '2024-02-03']
-date_range M: ['2024-01-31', '2024-02-29', '2024-03-31']
+date_range M raises: ValueError Invalid frequency: M. Failed to parse with error message: ValueError("'M' is no longer sup
 append raises: AttributeError 'DataFrame' object has no attribute 'append'
-applymap values: [2, 4, 6, 8]
+applymap raises: AttributeError 'DataFrame' object has no attribute 'applymap'
 missing column error: KeyError 'missing'
 missing label error: KeyError 99
 concat empty ok

--- stderr: 2024 (pandas 2.2) → 2026 (pandas 3.1) ---
--- 2024 (pandas 2.2) stderr
+++ 2026 (pandas 3.1) stderr
@@ -1,6 +0,0 @@
-<path>:51: FutureWarning: 'M' is deprecated and will be removed in a future version, please use 'ME' instead.
-  rng = pd.date_range("2024-01-01", periods=3, freq="M")
-<path>:63: FutureWarning: DataFrame.applymap has been deprecated. Use DataFrame.map instead.
-  mapped = df[["count"]].applymap(lambda v: v * 2)
-<path>:78: FutureWarning: The behavior of DataFrame concatenation with empty or all-NA entries is deprecated. In a future version, this will no longer exclude empty or all-NA columns when determining the result dtypes. To retain the old behavior, exclude the relevant entries before the concat operation.
-  pd.concat([df, pd.DataFrame(columns=df.columns)])

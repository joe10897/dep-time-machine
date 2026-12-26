# dep-time-machine report

Snippet: `research/probes/numpy_probe.py`  ·  Eras: `research/probes/eras_numpy.json`

# dep-time-machine results

## Summary

Era                              | Exit | Stdout   | Stderr  | Warnings | Time  | Installed    
-------------------------------- | ---- | -------- | ------- | -------- | ----- | -------------
2021 (numpy 1.26 (oldest cp312)) | 0    | 28 lines | 4 lines | 2        | 0.91s | numpy==1.26.0
2024 (numpy 2.1)                 | 0    | 27 lines | 4 lines | 2        | 1.07s | numpy==2.1.3 
2026 (numpy 2.5)                 | 0    | 27 lines | 2 lines | 1        | 0.4s  | numpy==2.5.5 

## Warnings

- 2021 (numpy 1.26 (oldest cp312)): 2 warning(s) (DeprecationWarning x1, RuntimeWarning x1)
  - RuntimeWarning: overflow encountered in scalar add
  - DeprecationWarning: Conversion of an array with ndim > 0 to a scalar is deprecated, and will error in future. Ensure you extract a single element from your a...
- 2024 (numpy 2.1): 2 warning(s) (DeprecationWarning x1, RuntimeWarning x1)
  - RuntimeWarning: overflow encountered in scalar add
  - DeprecationWarning: Conversion of an array with ndim > 0 to a scalar is deprecated, and will error in future. Ensure you extract a single element from your a...
- 2026 (numpy 2.5): 1 warning(s) (RuntimeWarning x1)
  - RuntimeWarning: overflow encountered in scalar add
- Gone in 2026 (numpy 2.5): DeprecationWarning: Conversion of an array with ndim > 0 to a scalar is deprecated, and will error in future. Ensure you extract a single element from your arra

## 2021 (numpy 1.26 (oldest cp312))

Exit code: 0  |  0.91s  |  numpy==1.26.0

### stdout
```
int dtype: int64
float dtype: float64
str dtype: <U2
bool sum dtype: int64
int8 array + python int dtype: int16
int8 array + python int value: [1001]
float32 scalar + python float type: float64
int8 overflow: -128
float repr: array([1.5       , 2.25      , 0.33333333])
float32 repr: array([1.5], dtype=float32)
large repr: array([ 0,  1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11, 12, 13, 14, 15, 16,
       17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33,
       34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50,
       51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67,
       68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84,
       85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99])
mean: 2.500000 std: 1.118034
percentile 25: 1.750000
median: 2.500000
sort with nan: [1.0, 2.0, 3.0, nan]
argsort with nan: [2, 3, 0, 1]
unique counts: [2, 2, 1]
RandomState randint: [51, 92, 14, 71, 60]
default_rng integers: [8, 77, 65, 43, 43]
int of 1-d array: 7
reshape error: ValueError cannot reshape array of size 6 into shape (4,2)
matmul error: ValueError matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,
index error: IndexError index 10 is out of bounds for axis 0 with size 3
```

### stderr
```
/home/hatch/workspace/proactivity/dep-time-machine/research/probes/numpy_probe.py:24: RuntimeWarning: overflow encountered in scalar add
  print("int8 overflow:", repr(np.int8(127) + np.int8(1)))
/home/hatch/workspace/proactivity/dep-time-machine/research/probes/numpy_probe.py:51: DeprecationWarning: Conversion of an array with ndim > 0 to a scalar is deprecated, and will error in future. Ensure you extract a single element from your array before performing this operation. (Deprecated NumPy 1.25.)
  print("int of 1-d array:", int(np.array([7])))
```

## 2024 (numpy 2.1)

Exit code: 0  |  1.07s  |  numpy==2.1.3

### stdout
```
int dtype: int64
float dtype: float64
str dtype: <U2
bool sum dtype: int64
int8 array + python int raises: OverflowError Python integer 1000 out of bounds for int8
float32 scalar + python float type: float32
int8 overflow: np.int8(-128)
float repr: array([1.5       , 2.25      , 0.33333333])
float32 repr: array([1.5], dtype=float32)
large repr: array([ 0,  1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11, 12, 13, 14, 15, 16,
       17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33,
       34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50,
       51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67,
       68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84,
       85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99])
mean: 2.500000 std: 1.118034
percentile 25: 1.750000
median: 2.500000
sort with nan: [1.0, 2.0, 3.0, nan]
argsort with nan: [2, 3, 0, 1]
unique counts: [2, 2, 1]
RandomState randint: [51, 92, 14, 71, 60]
default_rng integers: [8, 77, 65, 43, 43]
int of 1-d array: 7
reshape error: ValueError cannot reshape array of size 6 into shape (4,2)
matmul error: ValueError matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,
index error: IndexError index 10 is out of bounds for axis 0 with size 3
```

### stderr
```
/home/hatch/workspace/proactivity/dep-time-machine/research/probes/numpy_probe.py:24: RuntimeWarning: overflow encountered in scalar add
  print("int8 overflow:", repr(np.int8(127) + np.int8(1)))
/home/hatch/workspace/proactivity/dep-time-machine/research/probes/numpy_probe.py:51: DeprecationWarning: Conversion of an array with ndim > 0 to a scalar is deprecated, and will error in future. Ensure you extract a single element from your array before performing this operation. (Deprecated NumPy 1.25.)
  print("int of 1-d array:", int(np.array([7])))
```

## 2026 (numpy 2.5)

Exit code: 0  |  0.4s  |  numpy==2.5.5

### stdout
```
int dtype: int64
float dtype: float64
str dtype: <U2
bool sum dtype: int64
int8 array + python int raises: OverflowError Python integer 1000 out of bounds for int8
float32 scalar + python float type: float32
int8 overflow: np.int8(-128)
float repr: array([1.5       , 2.25      , 0.33333333])
float32 repr: array([1.5], dtype=float32)
large repr: array([ 0,  1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11, 12, 13, 14, 15, 16,
       17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33,
       34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50,
       51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67,
       68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84,
       85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99])
mean: 2.500000 std: 1.118034
percentile 25: 1.750000
median: 2.500000
sort with nan: [1.0, 2.0, 3.0, nan]
argsort with nan: [2, 3, 0, 1]
unique counts: [2, 2, 1]
RandomState randint: [51, 92, 14, 71, 60]
default_rng integers: [8, 77, 65, 43, 43]
int of 1-d array raises: TypeError only 0-dimensional arrays can be converted to Python scalars
reshape error: ValueError cannot reshape array of size 6 into shape (4,2)
matmul error: ValueError matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,
index error: IndexError index 10 is out of bounds for axis 0 with size 3
```

### stderr
```
/home/hatch/workspace/proactivity/dep-time-machine/research/probes/numpy_probe.py:24: RuntimeWarning: overflow encountered in scalar add
  print("int8 overflow:", repr(np.int8(127) + np.int8(1)))
```

## Diffs (consecutive eras)

--- stdout: 2021 (numpy 1.26 (oldest cp312)) → 2024 (numpy 2.1) ---
--- 2021 (numpy 1.26 (oldest cp312)) stdout
+++ 2024 (numpy 2.1) stdout
@@ -2,10 +2,9 @@
 float dtype: float64
 str dtype: <U2
 bool sum dtype: int64
-int8 array + python int dtype: int16
-int8 array + python int value: [1001]
-float32 scalar + python float type: float64
-int8 overflow: -128
+int8 array + python int raises: OverflowError Python integer 1000 out of bounds for int8
+float32 scalar + python float type: float32
+int8 overflow: np.int8(-128)
 float repr: array([1.5       , 2.25      , 0.33333333])
 float32 repr: array([1.5], dtype=float32)
 large repr: array([ 0,  1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11, 12, 13, 14, 15, 16,

--- stderr: 2021 (numpy 1.26 (oldest cp312)) → 2024 (numpy 2.1): identical ---

--- stdout: 2024 (numpy 2.1) → 2026 (numpy 2.5) ---
--- 2024 (numpy 2.1) stdout
+++ 2026 (numpy 2.5) stdout
@@ -21,7 +21,7 @@
 unique counts: [2, 2, 1]
 RandomState randint: [51, 92, 14, 71, 60]
 default_rng integers: [8, 77, 65, 43, 43]
-int of 1-d array: 7
+int of 1-d array raises: TypeError only 0-dimensional arrays can be converted to Python scalars
 reshape error: ValueError cannot reshape array of size 6 into shape (4,2)
 matmul error: ValueError matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,
 index error: IndexError index 10 is out of bounds for axis 0 with size 3

--- stderr: 2024 (numpy 2.1) → 2026 (numpy 2.5) ---
--- 2024 (numpy 2.1) stderr
+++ 2026 (numpy 2.5) stderr
@@ -1,4 +1,2 @@
 <path>:24: RuntimeWarning: overflow encountered in scalar add
   print("int8 overflow:", repr(np.int8(127) + np.int8(1)))
-<path>:51: DeprecationWarning: Conversion of an array with ndim > 0 to a scalar is deprecated, and will error in future. Ensure you extract a single element from your array before performing this operation. (Deprecated NumPy 1.25.)
-  print("int of 1-d array:", int(np.array([7])))

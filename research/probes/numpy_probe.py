"""Probe: numpy behaviour across eras (offline, deterministic).

Note: the 2021 era pins numpy 1.26.0, the oldest release with CPython
3.12 wheels (verified via the PyPI JSON API); true 2021 releases
(1.21.x) cannot install on Python 3.12.
"""
import numpy as np

# 1. dtype inference
print("int dtype:", np.array([1, 2, 3]).dtype)
print("float dtype:", np.array([1.0, 2]).dtype)
print("str dtype:", np.array(["a", "bb"]).dtype)
print("bool sum dtype:", np.array([True, True]).sum().dtype)

# 2. scalar promotion (NEP 50 changed this in numpy 2.0)
try:
    promoted = np.array([1], dtype=np.int8) + 1000
    print("int8 array + python int dtype:", promoted.dtype)
    print("int8 array + python int value:", promoted.tolist())
except Exception as exc:
    print("int8 array + python int raises:", type(exc).__name__, str(exc)[:90])
print("float32 scalar + python float type:", type(np.float32(1.5) + 1.0).__name__)
try:
    print("int8 overflow:", repr(np.int8(127) + np.int8(1)))
except Exception as exc:
    print("int8 overflow raises:", type(exc).__name__, str(exc)[:90])

# 3. repr formatting
print("float repr:", repr(np.array([1.5, 2.25, 1 / 3])))
print("float32 repr:", repr(np.array([1.5], dtype=np.float32)))
print("large repr:", repr(np.arange(100)))

# 4. statistics defaults
x = np.array([1.0, 2.0, 3.0, 4.0])
print("mean:", f"{x.mean():.6f}", "std:", f"{x.std():.6f}")
print("percentile 25:", f"{np.percentile(x, 25):.6f}")
print("median:", f"{np.median(x):.6f}")

# 5. nan handling / sorting
y = np.array([3.0, np.nan, 1.0, 2.0])
print("sort with nan:", np.sort(y).tolist())
print("argsort with nan:", np.argsort(y).tolist())
print("unique counts:", np.unique(np.array([2, 1, 2, 3, 1]), return_counts=True)[1].tolist())

# 6. seeded randomness (legacy stream is guaranteed stable)
print("RandomState randint:", np.random.RandomState(42).randint(0, 100, size=5).tolist())
print("default_rng integers:", np.random.default_rng(42).integers(0, 100, size=5).tolist())

# 7. deprecated conversion path
try:
    print("int of 1-d array:", int(np.array([7])))
except Exception as exc:
    print("int of 1-d array raises:", type(exc).__name__, str(exc)[:90])

# 8. error paths
try:
    np.arange(6).reshape(4, 2)
except Exception as exc:
    print("reshape error:", type(exc).__name__, str(exc)[:90])
try:
    np.ones((2, 3)) @ np.ones((4, 5))
except Exception as exc:
    print("matmul error:", type(exc).__name__, str(exc)[:90])
try:
    np.array([1, 2, 3])[10]
except Exception as exc:
    print("index error:", type(exc).__name__, str(exc)[:90])

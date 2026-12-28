# dep-time-machine report

Snippet: `research/probes/pytest_probe.py`  ·  Eras: `research/probes/eras_pytest_multi.json`

# dep-time-machine results

## Summary

Era                   | Exit | Stdout   | Stderr  | Warnings | Time  | Installed    
--------------------- | ---- | -------- | ------- | -------- | ----- | -------------
v6_2_2 (pytest 6.2.2) | 0    | 10 lines | 0 lines | 0        | 0.48s | pytest==6.2.2
v6_2_5 (pytest 6.2.5) | 0    | 10 lines | 0 lines | 0        | 0.7s  | pytest==6.2.5
v7_0_1 (pytest 7.0.1) | 0    | 10 lines | 2 lines | 1        | 0.52s | pytest==7.0.1
v7_1_3 (pytest 7.1.3) | 0    | 10 lines | 2 lines | 1        | 0.47s | pytest==7.1.3
v7_2_2 (pytest 7.2.2) | 0    | 12 lines | 0 lines | 0        | 0.37s | pytest==7.2.2
v7_4_2 (pytest 7.4.2) | 0    | 12 lines | 0 lines | 0        | 0.37s | pytest==7.4.2
v8_1_1 (pytest 8.1.1) | 0    | 12 lines | 0 lines | 0        | 0.35s | pytest==8.1.1
v8_3_3 (pytest 8.3.3) | 0    | 12 lines | 0 lines | 0        | 0.33s | pytest==8.3.3
v8_3_5 (pytest 8.3.5) | 0    | 12 lines | 0 lines | 0        | 0.39s | pytest==8.3.5
v9_0_0 (pytest 9.0.0) | 0    | 12 lines | 0 lines | 0        | 0.58s | pytest==9.0.0
v9_0_3 (pytest 9.0.3) | 0    | 12 lines | 0 lines | 0        | 0.78s | pytest==9.0.3
v9_2_0 (pytest 9.2.0) | 0    | 12 lines | 0 lines | 0        | 0.81s | pytest==9.2.0

## Warnings

- v6_2_2 (pytest 6.2.2): no warnings
- v6_2_5 (pytest 6.2.5): no warnings
- v7_0_1 (pytest 7.0.1): 1 warning(s) (DeprecationWarning x1)
  - DeprecationWarning: 'importlib.abc.TraversableResources' is deprecated and slated for removal in Python 3.14
- v7_1_3 (pytest 7.1.3): 1 warning(s) (DeprecationWarning x1)
  - DeprecationWarning: 'importlib.abc.TraversableResources' is deprecated and slated for removal in Python 3.14
- v7_2_2 (pytest 7.2.2): no warnings
- v7_4_2 (pytest 7.4.2): no warnings
- v8_1_1 (pytest 8.1.1): no warnings
- v8_3_3 (pytest 8.3.3): no warnings
- v8_3_5 (pytest 8.3.5): no warnings
- v9_0_0 (pytest 9.0.0): no warnings
- v9_0_3 (pytest 9.0.3): no warnings
- v9_2_0 (pytest 9.2.0): no warnings
- New in v7_0_1 (pytest 7.0.1): DeprecationWarning: 'importlib.abc.TraversableResources' is deprecated and slated for removal in Python 3.14
- Gone in v7_2_2 (pytest 7.2.2): DeprecationWarning: 'importlib.abc.TraversableResources' is deprecated and slated for removal in Python 3.14

## v6_2_2 (pytest 6.2.2)

Exit code: 0  |  0.48s  |  pytest==6.2.2

### stdout
```
approx close: True
approx far: False
approx rel: True
raises matched: True
raises mismatch raises: AssertionError Regex pattern 'nope' does not match 'bad value'.
warns matched: True
mark name: parametrize
mark args: ('x', [1, 2])
exit ok: 0 tests failed: 1
fixture scope: module
```

## v6_2_5 (pytest 6.2.5)

Exit code: 0  |  0.7s  |  pytest==6.2.5

### stdout
```
approx close: True
approx far: False
approx rel: True
raises matched: True
raises mismatch raises: AssertionError Regex pattern 'nope' does not match 'bad value'.
warns matched: True
mark name: parametrize
mark args: ('x', [1, 2])
exit ok: 0 tests failed: 1
fixture scope: module
```

## v7_0_1 (pytest 7.0.1)

Exit code: 0  |  0.52s  |  pytest==7.0.1

### stdout
```
approx close: True
approx far: False
approx rel: True
raises matched: True
raises mismatch raises: AssertionError Regex pattern 'nope' does not match 'bad value'.
warns matched: True
mark name: parametrize
mark args: ('x', [1, 2])
exit ok: 0 tests failed: 1
fixture scope: module
```

### stderr
```
/home/hatch/.cache/dep-time-machine/venvs/9e3c42c9791ac471/lib/python3.12/site-packages/_pytest/assertion/rewrite.py:281: DeprecationWarning: 'importlib.abc.TraversableResources' is deprecated and slated for removal in Python 3.14
  def get_resource_reader(self, name: str) -> importlib.abc.TraversableResources:  # type: ignore
```

## v7_1_3 (pytest 7.1.3)

Exit code: 0  |  0.47s  |  pytest==7.1.3

### stdout
```
approx close: True
approx far: False
approx rel: True
raises matched: True
raises mismatch raises: AssertionError Regex pattern 'nope' does not match 'bad value'.
warns matched: True
mark name: parametrize
mark args: ('x', [1, 2])
exit ok: 0 tests failed: 1
fixture scope: module
```

### stderr
```
/home/hatch/.cache/dep-time-machine/venvs/0dc9b111b011c2da/lib/python3.12/site-packages/_pytest/assertion/rewrite.py:278: DeprecationWarning: 'importlib.abc.TraversableResources' is deprecated and slated for removal in Python 3.14
  def get_resource_reader(self, name: str) -> importlib.abc.TraversableResources:  # type: ignore
```

## v7_2_2 (pytest 7.2.2)

Exit code: 0  |  0.37s  |  pytest==7.2.2

### stdout
```
approx close: True
approx far: False
approx rel: True
raises matched: True
raises mismatch raises: AssertionError Regex pattern did not match.
 Regex: 'nope'
 Input: 'bad value'
warns matched: True
mark name: parametrize
mark args: ('x', [1, 2])
exit ok: 0 tests failed: 1
fixture scope: module
```

## v7_4_2 (pytest 7.4.2)

Exit code: 0  |  0.37s  |  pytest==7.4.2

### stdout
```
approx close: True
approx far: False
approx rel: True
raises matched: True
raises mismatch raises: AssertionError Regex pattern did not match.
 Regex: 'nope'
 Input: 'bad value'
warns matched: True
mark name: parametrize
mark args: ('x', [1, 2])
exit ok: 0 tests failed: 1
fixture scope: module
```

## v8_1_1 (pytest 8.1.1)

Exit code: 0  |  0.35s  |  pytest==8.1.1

### stdout
```
approx close: True
approx far: False
approx rel: True
raises matched: True
raises mismatch raises: AssertionError Regex pattern did not match.
 Regex: 'nope'
 Input: 'bad value'
warns matched: True
mark name: parametrize
mark args: ('x', [1, 2])
exit ok: 0 tests failed: 1
fixture scope: module
```

## v8_3_3 (pytest 8.3.3)

Exit code: 0  |  0.33s  |  pytest==8.3.3

### stdout
```
approx close: True
approx far: False
approx rel: True
raises matched: True
raises mismatch raises: AssertionError Regex pattern did not match.
 Regex: 'nope'
 Input: 'bad value'
warns matched: True
mark name: parametrize
mark args: ('x', [1, 2])
exit ok: 0 tests failed: 1
fixture scope: module
```

## v8_3_5 (pytest 8.3.5)

Exit code: 0  |  0.39s  |  pytest==8.3.5

### stdout
```
approx close: True
approx far: False
approx rel: True
raises matched: True
raises mismatch raises: AssertionError Regex pattern did not match.
 Regex: 'nope'
 Input: 'bad value'
warns matched: True
mark name: parametrize
mark args: ('x', [1, 2])
exit ok: 0 tests failed: 1
fixture scope: module
```

## v9_0_0 (pytest 9.0.0)

Exit code: 0  |  0.58s  |  pytest==9.0.0

### stdout
```
approx close: True
approx far: False
approx rel: True
raises matched: True
raises mismatch raises: AssertionError Regex pattern did not match.
  Expected regex: 'nope'
  Actual message: 'bad value'
warns matched: True
mark name: parametrize
mark args: ('x', [1, 2])
exit ok: 0 tests failed: 1
fixture scope: missing
```

## v9_0_3 (pytest 9.0.3)

Exit code: 0  |  0.78s  |  pytest==9.0.3

### stdout
```
approx close: True
approx far: False
approx rel: True
raises matched: True
raises mismatch raises: AssertionError Regex pattern did not match.
  Expected regex: 'nope'
  Actual message: 'bad value'
warns matched: True
mark name: parametrize
mark args: ('x', [1, 2])
exit ok: 0 tests failed: 1
fixture scope: missing
```

## v9_2_0 (pytest 9.2.0)

Exit code: 0  |  0.81s  |  pytest==9.2.0

### stdout
```
approx close: True
approx far: False
approx rel: True
raises matched: True
raises mismatch raises: AssertionError Regex pattern did not match.
  Expected regex: 'nope'
  Actual message: 'bad value'
warns matched: True
mark name: parametrize
mark args: ('x', [1, 2])
exit ok: 0 tests failed: 1
fixture scope: missing
```

## Diffs (consecutive eras)

--- stdout: v6_2_2 (pytest 6.2.2) → v6_2_5 (pytest 6.2.5): identical ---

--- stderr: v6_2_2 (pytest 6.2.2) → v6_2_5 (pytest 6.2.5): identical ---

--- stdout: v6_2_5 (pytest 6.2.5) → v7_0_1 (pytest 7.0.1): identical ---

--- stderr: v6_2_5 (pytest 6.2.5) → v7_0_1 (pytest 7.0.1) ---
--- v6_2_5 (pytest 6.2.5) stderr
+++ v7_0_1 (pytest 7.0.1) stderr
@@ -0,0 +1,2 @@
+<path>:281: DeprecationWarning: 'importlib.abc.TraversableResources' is deprecated and slated for removal in Python 3.14
+  def get_resource_reader(self, name: str) -> importlib.abc.TraversableResources:  # type: ignore

--- stdout: v7_0_1 (pytest 7.0.1) → v7_1_3 (pytest 7.1.3): identical ---

--- stderr: v7_0_1 (pytest 7.0.1) → v7_1_3 (pytest 7.1.3) ---
--- v7_0_1 (pytest 7.0.1) stderr
+++ v7_1_3 (pytest 7.1.3) stderr
@@ -1,2 +1,2 @@
-<path>:281: DeprecationWarning: 'importlib.abc.TraversableResources' is deprecated and slated for removal in Python 3.14
+<path>:278: DeprecationWarning: 'importlib.abc.TraversableResources' is deprecated and slated for removal in Python 3.14
   def get_resource_reader(self, name: str) -> importlib.abc.TraversableResources:  # type: ignore

--- stdout: v7_1_3 (pytest 7.1.3) → v7_2_2 (pytest 7.2.2) ---
--- v7_1_3 (pytest 7.1.3) stdout
+++ v7_2_2 (pytest 7.2.2) stdout
@@ -2,7 +2,9 @@
 approx far: False
 approx rel: True
 raises matched: True
-raises mismatch raises: AssertionError Regex pattern 'nope' does not match 'bad value'.
+raises mismatch raises: AssertionError Regex pattern did not match.
+ Regex: 'nope'
+ Input: 'bad value'
 warns matched: True
 mark name: parametrize
 mark args: ('x', [1, 2])

--- stderr: v7_1_3 (pytest 7.1.3) → v7_2_2 (pytest 7.2.2) ---
--- v7_1_3 (pytest 7.1.3) stderr
+++ v7_2_2 (pytest 7.2.2) stderr
@@ -1,2 +0,0 @@
-<path>:278: DeprecationWarning: 'importlib.abc.TraversableResources' is deprecated and slated for removal in Python 3.14
-  def get_resource_reader(self, name: str) -> importlib.abc.TraversableResources:  # type: ignore

--- stdout: v7_2_2 (pytest 7.2.2) → v7_4_2 (pytest 7.4.2): identical ---

--- stderr: v7_2_2 (pytest 7.2.2) → v7_4_2 (pytest 7.4.2): identical ---

--- stdout: v7_4_2 (pytest 7.4.2) → v8_1_1 (pytest 8.1.1): identical ---

--- stderr: v7_4_2 (pytest 7.4.2) → v8_1_1 (pytest 8.1.1): identical ---

--- stdout: v8_1_1 (pytest 8.1.1) → v8_3_3 (pytest 8.3.3): identical ---

--- stderr: v8_1_1 (pytest 8.1.1) → v8_3_3 (pytest 8.3.3): identical ---

--- stdout: v8_3_3 (pytest 8.3.3) → v8_3_5 (pytest 8.3.5): identical ---

--- stderr: v8_3_3 (pytest 8.3.3) → v8_3_5 (pytest 8.3.5): identical ---

--- stdout: v8_3_5 (pytest 8.3.5) → v9_0_0 (pytest 9.0.0) ---
--- v8_3_5 (pytest 8.3.5) stdout
+++ v9_0_0 (pytest 9.0.0) stdout
@@ -3,10 +3,10 @@
 approx rel: True
 raises matched: True
 raises mismatch raises: AssertionError Regex pattern did not match.
- Regex: 'nope'
- Input: 'bad value'
+  Expected regex: 'nope'
+  Actual message: 'bad value'
 warns matched: True
 mark name: parametrize
 mark args: ('x', [1, 2])
 exit ok: 0 tests failed: 1
-fixture scope: module
+fixture scope: missing

--- stderr: v8_3_5 (pytest 8.3.5) → v9_0_0 (pytest 9.0.0): identical ---

--- stdout: v9_0_0 (pytest 9.0.0) → v9_0_3 (pytest 9.0.3): identical ---

--- stderr: v9_0_0 (pytest 9.0.0) → v9_0_3 (pytest 9.0.3): identical ---

--- stdout: v9_0_3 (pytest 9.0.3) → v9_2_0 (pytest 9.2.0): identical ---

--- stderr: v9_0_3 (pytest 9.0.3) → v9_2_0 (pytest 9.2.0): identical ---

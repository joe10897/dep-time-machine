# dep-time-machine report

Snippet: `research/probes/pytest_probe.py`  ·  Eras: `research/probes/eras_pytest.json`

# dep-time-machine results

## Summary

Era               | Exit | Stdout   | Stderr  | Warnings | Time  | Installed    
----------------- | ---- | -------- | ------- | -------- | ----- | -------------
2021 (pytest 6.2) | 0    | 10 lines | 0 lines | 0        | 0.64s | pytest==6.2.5
2024 (pytest 8.3) | 0    | 12 lines | 0 lines | 0        | 0.66s | pytest==8.3.4
2026 (pytest 9.2) | 0    | 12 lines | 0 lines | 0        | 0.99s | pytest==9.2.0

## Warnings

No warnings captured in stderr.

## 2021 (pytest 6.2)

Exit code: 0  |  0.64s  |  pytest==6.2.5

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

## 2024 (pytest 8.3)

Exit code: 0  |  0.66s  |  pytest==8.3.4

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

## 2026 (pytest 9.2)

Exit code: 0  |  0.99s  |  pytest==9.2.0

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

--- stdout: 2021 (pytest 6.2) → 2024 (pytest 8.3) ---
--- 2021 (pytest 6.2) stdout
+++ 2024 (pytest 8.3) stdout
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

--- stderr: 2021 (pytest 6.2) → 2024 (pytest 8.3): identical ---

--- stdout: 2024 (pytest 8.3) → 2026 (pytest 9.2) ---
--- 2024 (pytest 8.3) stdout
+++ 2026 (pytest 9.2) stdout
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

--- stderr: 2024 (pytest 8.3) → 2026 (pytest 9.2): identical ---

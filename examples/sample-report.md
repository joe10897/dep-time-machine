# dep-time-machine report

Snippet: `examples/demo.py`  ·  Eras: `examples/eras.json`

# dep-time-machine results

## Summary

Era                   | Exit | Stdout  | Stderr  | Warnings | Time  | Installed        
--------------------- | ---- | ------- | ------- | -------- | ----- | -----------------
2021 (pydantic v1)    | 0    | 4 lines | 0 lines | 0        | 0.1s  | pydantic==1.10.13
2024 (pydantic v2)    | 0    | 5 lines | 0 lines | 0        | 0.19s | pydantic==2.11.0 
2026 (pydantic v2.14) | 0    | 5 lines | 0 lines | 0        | 0.2s  | pydantic==2.14.4 

## Warnings

No warnings captured in stderr.

## 2021 (pydantic v1)

Exit code: 0  |  0.1s  |  pydantic==1.10.13

### stdout
```
pydantic version: 1.10.13
1 validation error for User
age
  value is not a valid integer (type=type_error.integer)
```

## 2024 (pydantic v2)

Exit code: 0  |  0.19s  |  pydantic==2.11.0

### stdout
```
pydantic version: 2.11.0
1 validation error for User
age
  Input should be a valid integer, unable to parse string as an integer [type=int_parsing, input_value='not-a-number', input_type=str]
    For further information visit https://errors.pydantic.dev/2.11/v/int_parsing
```

## 2026 (pydantic v2.14)

Exit code: 0  |  0.2s  |  pydantic==2.14.4

### stdout
```
pydantic version: 2.14.4
1 validation error for User
age
  Input should be a valid integer, unable to parse string as an integer [type=int_parsing, input_value='not-a-number', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/int_parsing
```

## Diffs (consecutive eras)

--- stdout: 2021 (pydantic v1) → 2024 (pydantic v2) ---
--- 2021 (pydantic v1) stdout
+++ 2024 (pydantic v2) stdout
@@ -1,4 +1,5 @@
-pydantic version: 1.10.13
+pydantic version: 2.11.0
 1 validation error for User
 age
-  value is not a valid integer (type=type_error.integer)
+  Input should be a valid integer, unable to parse string as an integer [type=int_parsing, input_value='not-a-number', input_type=str]
+    For further information visit https://errors.pydantic.dev/2.11/v/int_parsing

--- stderr: 2021 (pydantic v1) → 2024 (pydantic v2): identical ---

--- stdout: 2024 (pydantic v2) → 2026 (pydantic v2.14) ---
--- 2024 (pydantic v2) stdout
+++ 2026 (pydantic v2.14) stdout
@@ -1,5 +1,5 @@
-pydantic version: 2.11.0
+pydantic version: 2.14.4
 1 validation error for User
 age
   Input should be a valid integer, unable to parse string as an integer [type=int_parsing, input_value='not-a-number', input_type=str]
-    For further information visit https://errors.pydantic.dev/2.11/v/int_parsing
+    For further information visit https://errors.pydantic.dev/2.14/v/int_parsing

--- stderr: 2024 (pydantic v2) → 2026 (pydantic v2.14): identical ---

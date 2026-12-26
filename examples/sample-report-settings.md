# dep-time-machine report

Snippet: `examples/demo_settings.py`  ·  Eras: `examples/eras_settings.json`

# dep-time-machine results

## Summary

Era                   | Exit | Stdout  | Stderr  | Warnings | Time  | Installed                                  
--------------------- | ---- | ------- | ------- | -------- | ----- | -------------------------------------------
2021 (pydantic v1)    | 0    | 4 lines | 0 lines | 0        | 0.1s  | pydantic==1.10.13                          
2024 (pydantic v2)    | 0    | 6 lines | 0 lines | 0        | 0.21s | pydantic==2.11.0, pydantic-settings==2.5.2 
2026 (pydantic v2.14) | 0    | 6 lines | 0 lines | 0        | 0.25s | pydantic==2.14.4, pydantic-settings==2.13.0

## Warnings

No warnings captured in stderr.

## 2021 (pydantic v1)

Exit code: 0  |  0.1s  |  pydantic==1.10.13

### stdout
```
pydantic version: 1.10.13
pydantic-settings version: ERROR ModuleNotFoundError: No module named 'pydantic_settings'
pydantic.BaseSettings: OK {'app_name': 'from-env', 'debug': True}
pydantic_settings.BaseSettings: ERROR ModuleNotFoundError: No module named 'pydantic_settings'
```

## 2024 (pydantic v2)

Exit code: 0  |  0.21s  |  pydantic==2.11.0, pydantic-settings==2.5.2

### stdout
```
pydantic version: 2.11.0
pydantic-settings version: 2.5.2
pydantic.BaseSettings: ERROR PydanticImportError: `BaseSettings` has been moved to the `pydantic-settings` package. See https://docs.pydantic.dev/2.11/migration/#basesettings-has-moved-to-pydantic-settings for more details.

For further information visit https://errors.pydantic.dev/2.11/u/import-error
pydantic_settings.BaseSettings: OK {'app_name': 'from-env', 'debug': True}
```

## 2026 (pydantic v2.14)

Exit code: 0  |  0.25s  |  pydantic==2.14.4, pydantic-settings==2.13.0

### stdout
```
pydantic version: 2.14.4
pydantic-settings version: 2.13.0
pydantic.BaseSettings: ERROR PydanticImportError: `BaseSettings` has been moved to the `pydantic-settings` package. See https://pydantic.dev/docs/validation/2.14/migration/#basesettings-has-moved-to-pydantic-settings for more details.

For further information visit https://errors.pydantic.dev/2.14/u/import-error
pydantic_settings.BaseSettings: OK {'app_name': 'from-env', 'debug': True}
```

## Diffs (consecutive eras)

--- stdout: 2021 (pydantic v1) → 2024 (pydantic v2) ---
--- 2021 (pydantic v1) stdout
+++ 2024 (pydantic v2) stdout
@@ -1,4 +1,6 @@
-pydantic version: 1.10.13
-pydantic-settings version: ERROR ModuleNotFoundError: No module named 'pydantic_settings'
-pydantic.BaseSettings: OK {'app_name': 'from-env', 'debug': True}
-pydantic_settings.BaseSettings: ERROR ModuleNotFoundError: No module named 'pydantic_settings'
+pydantic version: 2.11.0
+pydantic-settings version: 2.5.2
+pydantic.BaseSettings: ERROR PydanticImportError: `BaseSettings` has been moved to the `pydantic-settings` package. See https://docs.pydantic.dev/2.11/migration/#basesettings-has-moved-to-pydantic-settings for more details.
+
+For further information visit https://errors.pydantic.dev/2.11/u/import-error
+pydantic_settings.BaseSettings: OK {'app_name': 'from-env', 'debug': True}

--- stderr: 2021 (pydantic v1) → 2024 (pydantic v2): identical ---

--- stdout: 2024 (pydantic v2) → 2026 (pydantic v2.14) ---
--- 2024 (pydantic v2) stdout
+++ 2026 (pydantic v2.14) stdout
@@ -1,6 +1,6 @@
-pydantic version: 2.11.0
-pydantic-settings version: 2.5.2
-pydantic.BaseSettings: ERROR PydanticImportError: `BaseSettings` has been moved to the `pydantic-settings` package. See https://docs.pydantic.dev/2.11/migration/#basesettings-has-moved-to-pydantic-settings for more details.
+pydantic version: 2.14.4
+pydantic-settings version: 2.13.0
+pydantic.BaseSettings: ERROR PydanticImportError: `BaseSettings` has been moved to the `pydantic-settings` package. See https://pydantic.dev/docs/validation/2.14/migration/#basesettings-has-moved-to-pydantic-settings for more details.
 
-For further information visit https://errors.pydantic.dev/2.11/u/import-error
+For further information visit https://errors.pydantic.dev/2.14/u/import-error
 pydantic_settings.BaseSettings: OK {'app_name': 'from-env', 'debug': True}

--- stderr: 2024 (pydantic v2) → 2026 (pydantic v2.14): identical ---

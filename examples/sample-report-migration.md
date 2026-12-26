# dep-time-machine report

Snippet: `examples/demo_migration.py`  ·  Eras: `examples/eras.json`

# dep-time-machine results

## Summary

Era                   | Exit | Stdout  | Stderr  | Warnings | Time  | Installed        
--------------------- | ---- | ------- | ------- | -------- | ----- | -----------------
2021 (pydantic v1)    | 0    | 3 lines | 0 lines | 0        | 0.1s  | pydantic==1.10.13
2024 (pydantic v2)    | 0    | 3 lines | 9 lines | 4        | 0.19s | pydantic==2.11.0 
2026 (pydantic v2.14) | 0    | 3 lines | 9 lines | 4        | 0.2s  | pydantic==2.14.4 

## Warnings

- 2021 (pydantic v1): no warnings
- 2024 (pydantic v2): 4 warning(s) (PydanticDeprecatedSince20 x3, UserWarning x1)
  - PydanticDeprecatedSince20: Pydantic V1 style `@validator` validators are deprecated. You should migrate to Pydantic V2 style `@field_validator` validators, see the ...
  - PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V...
  - UserWarning: Valid config keys have changed in V2:
  - PydanticDeprecatedSince20: The `from_orm` method is deprecated; set `model_config['from_attributes']=True` and use `model_validate` instead. Deprecated in Pydantic ...
- 2026 (pydantic v2.14): 4 warning(s) (PydanticDeprecatedSince20 x3, UserWarning x1)
  - PydanticDeprecatedSince20: Pydantic V1 style `@validator` validators are deprecated. You should migrate to Pydantic V2 style `@field_validator` validators, see the ...
  - PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V...
  - UserWarning: Valid config keys have changed in V2:
  - PydanticDeprecatedSince20: The `from_orm` method is deprecated; set `model_config['from_attributes']=True` and use `model_validate` instead. Deprecated in Pydantic ...
- New in 2024 (pydantic v2): PydanticDeprecatedSince20: Pydantic V1 style `@validator` validators are deprecated. You should migrate to Pydantic V2 style `@field_validator` validators, see the mig
- New in 2024 (pydantic v2): PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 M
- New in 2024 (pydantic v2): PydanticDeprecatedSince20: The `from_orm` method is deprecated; set `model_config['from_attributes']=True` and use `model_validate` instead. Deprecated in Pydantic V2.
- New in 2024 (pydantic v2): UserWarning: Valid config keys have changed in V2:

## 2021 (pydantic v1)

Exit code: 0  |  0.1s  |  pydantic==1.10.13

### stdout
```
pydantic version: 1.10.13
v1 style (@validator + Config.orm_mode + from_orm): OK {'name': 'Ada Lovelace', 'age': 36}
v2 style (@field_validator + ConfigDict(from_attributes=True) + model_validate): ERROR ImportError: cannot import name 'field_validator' from 'pydantic' (/tmp/deptime-hz0ab2wu/venv-2021/lib/python3.12/site-packages/pydantic/__init__.py)
```

## 2024 (pydantic v2)

Exit code: 0  |  0.19s  |  pydantic==2.11.0

### stdout
```
pydantic version: 2.11.0
v1 style (@validator + Config.orm_mode + from_orm): ERROR PydanticUserError: You must set the config attribute `from_attributes=True` to use from_orm
v2 style (@field_validator + ConfigDict(from_attributes=True) + model_validate): OK {'name': 'Ada Lovelace', 'age': 36}
```

### stderr
```
/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_migration.py:48: PydanticDeprecatedSince20: Pydantic V1 style `@validator` validators are deprecated. You should migrate to Pydantic V2 style `@field_validator` validators, see the migration guide for more details. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
  @validator("name")
/tmp/deptime-8nh5f33f/venv-2024/lib/python3.12/site-packages/pydantic/_internal/_config.py:323: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
  warnings.warn(DEPRECATION_MESSAGE, DeprecationWarning)
/tmp/deptime-8nh5f33f/venv-2024/lib/python3.12/site-packages/pydantic/_internal/_config.py:373: UserWarning: Valid config keys have changed in V2:
* 'orm_mode' has been renamed to 'from_attributes'
  warnings.warn(message, UserWarning)
/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_migration.py:55: PydanticDeprecatedSince20: The `from_orm` method is deprecated; set `model_config['from_attributes']=True` and use `model_validate` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
  user = User.from_orm(Row("  ada lovelace ", 36))
```

## 2026 (pydantic v2.14)

Exit code: 0  |  0.2s  |  pydantic==2.14.4

### stdout
```
pydantic version: 2.14.4
v1 style (@validator + Config.orm_mode + from_orm): ERROR PydanticUserError: You must set the config attribute `from_attributes=True` to use from_orm
v2 style (@field_validator + ConfigDict(from_attributes=True) + model_validate): OK {'name': 'Ada Lovelace', 'age': 36}
```

### stderr
```
/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_migration.py:48: PydanticDeprecatedSince20: Pydantic V1 style `@validator` validators are deprecated. You should migrate to Pydantic V2 style `@field_validator` validators, see the migration guide for more details. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.14/migration/
  @validator("name")
/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_migration.py:44: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.14/migration/
  class User(BaseModel):
/tmp/deptime-ynfl_qq9/venv-2026/lib/python3.12/site-packages/pydantic/_internal/_config.py:408: UserWarning: Valid config keys have changed in V2:
* 'orm_mode' has been renamed to 'from_attributes'
  warnings.warn(message, UserWarning)
/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_migration.py:55: PydanticDeprecatedSince20: The `from_orm` method is deprecated; set `model_config['from_attributes']=True` and use `model_validate` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.14/migration/
  user = User.from_orm(Row("  ada lovelace ", 36))
```

## Diffs (consecutive eras)

--- stdout: 2021 (pydantic v1) → 2024 (pydantic v2) ---
--- 2021 (pydantic v1) stdout
+++ 2024 (pydantic v2) stdout
@@ -1,3 +1,3 @@
-pydantic version: 1.10.13
-v1 style (@validator + Config.orm_mode + from_orm): OK {'name': 'Ada Lovelace', 'age': 36}
-v2 style (@field_validator + ConfigDict(from_attributes=True) + model_validate): ERROR ImportError: cannot import name 'field_validator' from 'pydantic' (/tmp/deptime-hz0ab2wu/venv-2021/lib/python3.12/site-packages/pydantic/__init__.py)
+pydantic version: 2.11.0
+v1 style (@validator + Config.orm_mode + from_orm): ERROR PydanticUserError: You must set the config attribute `from_attributes=True` to use from_orm
+v2 style (@field_validator + ConfigDict(from_attributes=True) + model_validate): OK {'name': 'Ada Lovelace', 'age': 36}

--- stderr: 2021 (pydantic v1) → 2024 (pydantic v2) ---
--- 2021 (pydantic v1) stderr
+++ 2024 (pydantic v2) stderr
@@ -0,0 +1,9 @@
+/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_migration.py:48: PydanticDeprecatedSince20: Pydantic V1 style `@validator` validators are deprecated. You should migrate to Pydantic V2 style `@field_validator` validators, see the migration guide for more details. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
+  @validator("name")
+/tmp/deptime-8nh5f33f/venv-2024/lib/python3.12/site-packages/pydantic/_internal/_config.py:323: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
+  warnings.warn(DEPRECATION_MESSAGE, DeprecationWarning)
+/tmp/deptime-8nh5f33f/venv-2024/lib/python3.12/site-packages/pydantic/_internal/_config.py:373: UserWarning: Valid config keys have changed in V2:
+* 'orm_mode' has been renamed to 'from_attributes'
+  warnings.warn(message, UserWarning)
+/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_migration.py:55: PydanticDeprecatedSince20: The `from_orm` method is deprecated; set `model_config['from_attributes']=True` and use `model_validate` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
+  user = User.from_orm(Row("  ada lovelace ", 36))

--- stdout: 2024 (pydantic v2) → 2026 (pydantic v2.14) ---
--- 2024 (pydantic v2) stdout
+++ 2026 (pydantic v2.14) stdout
@@ -1,3 +1,3 @@
-pydantic version: 2.11.0
+pydantic version: 2.14.4
 v1 style (@validator + Config.orm_mode + from_orm): ERROR PydanticUserError: You must set the config attribute `from_attributes=True` to use from_orm
 v2 style (@field_validator + ConfigDict(from_attributes=True) + model_validate): OK {'name': 'Ada Lovelace', 'age': 36}

--- stderr: 2024 (pydantic v2) → 2026 (pydantic v2.14) ---
--- 2024 (pydantic v2) stderr
+++ 2026 (pydantic v2.14) stderr
@@ -1,9 +1,9 @@
-/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_migration.py:48: PydanticDeprecatedSince20: Pydantic V1 style `@validator` validators are deprecated. You should migrate to Pydantic V2 style `@field_validator` validators, see the migration guide for more details. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
+/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_migration.py:48: PydanticDeprecatedSince20: Pydantic V1 style `@validator` validators are deprecated. You should migrate to Pydantic V2 style `@field_validator` validators, see the migration guide for more details. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.14/migration/
   @validator("name")
-/tmp/deptime-8nh5f33f/venv-2024/lib/python3.12/site-packages/pydantic/_internal/_config.py:323: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
-  warnings.warn(DEPRECATION_MESSAGE, DeprecationWarning)
-/tmp/deptime-8nh5f33f/venv-2024/lib/python3.12/site-packages/pydantic/_internal/_config.py:373: UserWarning: Valid config keys have changed in V2:
+/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_migration.py:44: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.14/migration/
+  class User(BaseModel):
+/tmp/deptime-ynfl_qq9/venv-2026/lib/python3.12/site-packages/pydantic/_internal/_config.py:408: UserWarning: Valid config keys have changed in V2:
 * 'orm_mode' has been renamed to 'from_attributes'
   warnings.warn(message, UserWarning)
-/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_migration.py:55: PydanticDeprecatedSince20: The `from_orm` method is deprecated; set `model_config['from_attributes']=True` and use `model_validate` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
+/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_migration.py:55: PydanticDeprecatedSince20: The `from_orm` method is deprecated; set `model_config['from_attributes']=True` and use `model_validate` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.14/migration/
   user = User.from_orm(Row("  ada lovelace ", 36))

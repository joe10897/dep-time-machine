# dep-time-machine report

Snippet: `examples/demo_api.py`  ·  Eras: `examples/eras.json`

# dep-time-machine results

## Summary

Era                   | Exit | Stdout  | Stderr  | Warnings | Time  | Installed        
--------------------- | ---- | ------- | ------- | -------- | ----- | -----------------
2021 (pydantic v1)    | 0    | 7 lines | 0 lines | 0        | 0.1s  | pydantic==1.10.13
2024 (pydantic v2)    | 0    | 7 lines | 6 lines | 3        | 0.19s | pydantic==2.11.0 
2026 (pydantic v2.14) | 0    | 7 lines | 6 lines | 3        | 0.21s | pydantic==2.14.4 

## Warnings

- 2021 (pydantic v1): no warnings
- 2024 (pydantic v2): 3 warning(s) (PydanticDeprecatedSince20 x3)
  - PydanticDeprecatedSince20: The `dict` method is deprecated; use `model_dump` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration G...
  - PydanticDeprecatedSince20: The `json` method is deprecated; use `model_dump_json` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migrat...
  - PydanticDeprecatedSince20: The `schema` method is deprecated; use `model_json_schema` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Mi...
- 2026 (pydantic v2.14): 3 warning(s) (PydanticDeprecatedSince20 x3)
  - PydanticDeprecatedSince20: The `dict` method is deprecated; use `model_dump` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration G...
  - PydanticDeprecatedSince20: The `json` method is deprecated; use `model_dump_json` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migrat...
  - PydanticDeprecatedSince20: The `schema` method is deprecated; use `model_json_schema` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Mi...
- New in 2024 (pydantic v2): PydanticDeprecatedSince20: The `dict` method is deprecated; use `model_dump` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guid
- New in 2024 (pydantic v2): PydanticDeprecatedSince20: The `json` method is deprecated; use `model_dump_json` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration
- New in 2024 (pydantic v2): PydanticDeprecatedSince20: The `schema` method is deprecated; use `model_json_schema` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migra

## 2021 (pydantic v1)

Exit code: 0  |  0.1s  |  pydantic==1.10.13

### stdout
```
pydantic version: 1.10.13
instance.dict(): OK {"age": 25, "name": "Ada"}
instance.model_dump(): ERROR AttributeError: 'User' object has no attribute 'model_dump'
instance.json(): OK {"name": "Ada", "age": 25}
instance.model_dump_json(): ERROR AttributeError: 'User' object has no attribute 'model_dump_json'
User.schema(): OK {"properties": {"age": {"title": "Age", "type": "integer"}, "name": {"title": "Name", "type": "string"}}, "required": ["
User.model_json_schema(): ERROR AttributeError: type object 'User' has no attribute 'model_json_schema'
```

## 2024 (pydantic v2)

Exit code: 0  |  0.19s  |  pydantic==2.11.0

### stdout
```
pydantic version: 2.11.0
instance.dict(): OK {"age": 25, "name": "Ada"}
instance.model_dump(): OK {"age": 25, "name": "Ada"}
instance.json(): OK {"name":"Ada","age":25}
instance.model_dump_json(): OK {"name":"Ada","age":25}
User.schema(): OK {"properties": {"age": {"title": "Age", "type": "integer"}, "name": {"title": "Name", "type": "string"}}, "required": ["
User.model_json_schema(): OK {"properties": {"age": {"title": "Age", "type": "integer"}, "name": {"title": "Name", "type": "string"}}, "required": ["
```

### stderr
```
/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_api.py:42: PydanticDeprecatedSince20: The `dict` method is deprecated; use `model_dump` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
  try_call("instance.dict()", lambda: user.dict())
/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_api.py:44: PydanticDeprecatedSince20: The `json` method is deprecated; use `model_dump_json` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
  try_call("instance.json()", lambda: user.json())
/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_api.py:46: PydanticDeprecatedSince20: The `schema` method is deprecated; use `model_json_schema` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
  try_call("User.schema()", lambda: User.schema())
```

## 2026 (pydantic v2.14)

Exit code: 0  |  0.21s  |  pydantic==2.14.4

### stdout
```
pydantic version: 2.14.4
instance.dict(): OK {"age": 25, "name": "Ada"}
instance.model_dump(): OK {"age": 25, "name": "Ada"}
instance.json(): OK {"name":"Ada","age":25}
instance.model_dump_json(): OK {"name":"Ada","age":25}
User.schema(): OK {"properties": {"age": {"title": "Age", "type": "integer"}, "name": {"title": "Name", "type": "string"}}, "required": ["
User.model_json_schema(): OK {"properties": {"age": {"title": "Age", "type": "integer"}, "name": {"title": "Name", "type": "string"}}, "required": ["
```

### stderr
```
/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_api.py:42: PydanticDeprecatedSince20: The `dict` method is deprecated; use `model_dump` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.14/migration/
  try_call("instance.dict()", lambda: user.dict())
/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_api.py:44: PydanticDeprecatedSince20: The `json` method is deprecated; use `model_dump_json` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.14/migration/
  try_call("instance.json()", lambda: user.json())
/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_api.py:46: PydanticDeprecatedSince20: The `schema` method is deprecated; use `model_json_schema` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.14/migration/
  try_call("User.schema()", lambda: User.schema())
```

## Diffs (consecutive eras)

--- stdout: 2021 (pydantic v1) → 2024 (pydantic v2) ---
--- 2021 (pydantic v1) stdout
+++ 2024 (pydantic v2) stdout
@@ -1,7 +1,7 @@
-pydantic version: 1.10.13
+pydantic version: 2.11.0
 instance.dict(): OK {"age": 25, "name": "Ada"}
-instance.model_dump(): ERROR AttributeError: 'User' object has no attribute 'model_dump'
-instance.json(): OK {"name": "Ada", "age": 25}
-instance.model_dump_json(): ERROR AttributeError: 'User' object has no attribute 'model_dump_json'
+instance.model_dump(): OK {"age": 25, "name": "Ada"}
+instance.json(): OK {"name":"Ada","age":25}
+instance.model_dump_json(): OK {"name":"Ada","age":25}
 User.schema(): OK {"properties": {"age": {"title": "Age", "type": "integer"}, "name": {"title": "Name", "type": "string"}}, "required": ["
-User.model_json_schema(): ERROR AttributeError: type object 'User' has no attribute 'model_json_schema'
+User.model_json_schema(): OK {"properties": {"age": {"title": "Age", "type": "integer"}, "name": {"title": "Name", "type": "string"}}, "required": ["

--- stderr: 2021 (pydantic v1) → 2024 (pydantic v2) ---
--- 2021 (pydantic v1) stderr
+++ 2024 (pydantic v2) stderr
@@ -0,0 +1,6 @@
+/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_api.py:42: PydanticDeprecatedSince20: The `dict` method is deprecated; use `model_dump` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
+  try_call("instance.dict()", lambda: user.dict())
+/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_api.py:44: PydanticDeprecatedSince20: The `json` method is deprecated; use `model_dump_json` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
+  try_call("instance.json()", lambda: user.json())
+/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_api.py:46: PydanticDeprecatedSince20: The `schema` method is deprecated; use `model_json_schema` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
+  try_call("User.schema()", lambda: User.schema())

--- stdout: 2024 (pydantic v2) → 2026 (pydantic v2.14) ---
--- 2024 (pydantic v2) stdout
+++ 2026 (pydantic v2.14) stdout
@@ -1,4 +1,4 @@
-pydantic version: 2.11.0
+pydantic version: 2.14.4
 instance.dict(): OK {"age": 25, "name": "Ada"}
 instance.model_dump(): OK {"age": 25, "name": "Ada"}
 instance.json(): OK {"name":"Ada","age":25}

--- stderr: 2024 (pydantic v2) → 2026 (pydantic v2.14) ---
--- 2024 (pydantic v2) stderr
+++ 2026 (pydantic v2.14) stderr
@@ -1,6 +1,6 @@
-/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_api.py:42: PydanticDeprecatedSince20: The `dict` method is deprecated; use `model_dump` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
+/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_api.py:42: PydanticDeprecatedSince20: The `dict` method is deprecated; use `model_dump` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.14/migration/
   try_call("instance.dict()", lambda: user.dict())
-/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_api.py:44: PydanticDeprecatedSince20: The `json` method is deprecated; use `model_dump_json` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
+/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_api.py:44: PydanticDeprecatedSince20: The `json` method is deprecated; use `model_dump_json` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.14/migration/
   try_call("instance.json()", lambda: user.json())
-/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_api.py:46: PydanticDeprecatedSince20: The `schema` method is deprecated; use `model_json_schema` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
+/home/hatch/workspace/proactivity/dep-time-machine/examples/demo_api.py:46: PydanticDeprecatedSince20: The `schema` method is deprecated; use `model_json_schema` instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.14/migration/
   try_call("User.schema()", lambda: User.schema())

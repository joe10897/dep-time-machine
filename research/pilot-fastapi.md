# dep-time-machine report

Snippet: `research/probes/fastapi_probe.py`  ·  Eras: `research/probes/eras_fastapi.json`

# dep-time-machine results

## Summary

Era                                    | Exit | Stdout   | Stderr  | Warnings | Time  | Installed                                           
-------------------------------------- | ---- | -------- | ------- | -------- | ----- | ----------------------------------------------------
2021 (fastapi 0.70 + pydantic 1.10)    | 0    | 15 lines | 0 lines | 0        | 0.38s | fastapi==0.70.1, pydantic==1.10.13, requests==2.26.0
2024 (fastapi 0.115 + pydantic 2.10)   | 0    | 15 lines | 2 lines | 1        | 1.46s | fastapi==0.115.6, pydantic==2.10.4, httpx==0.27.2   
2026 (fastapi 0.168 + pydantic latest) | 0    | 15 lines | 2 lines | 1        | 2.0s  | fastapi==0.168.5, httpx==0.29.0                     

## Warnings

- 2021 (fastapi 0.70 + pydantic 1.10): no warnings
- 2024 (fastapi 0.115 + pydantic 2.10): 1 warning(s) (DeprecationWarning x1)
  - DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
- 2026 (fastapi 0.168 + pydantic latest): 1 warning(s) (StarletteDeprecationWarning x1)
  - StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
- New in 2024 (fastapi 0.115 + pydantic 2.10): DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
- New in 2026 (fastapi 0.168 + pydantic latest): StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
- Gone in 2026 (fastapi 0.168 + pydantic latest): DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.

## 2021 (fastapi 0.70 + pydantic 1.10)

Exit code: 0  |  0.38s  |  fastapi==0.70.1, pydantic==1.10.13, requests==2.26.0

### stdout
```
get item: 200 {"item_id": 42, "q": "all"}
get item q: 200 {"item_id": 42, "q": "books"}
bad path type: 422 {"detail": [{"loc": ["path", "item_id"], "msg": "value is not a valid integer", "type": "type_error.integer"}]}
long query: 422 {"detail": [{"ctx": {"limit_value": 10}, "loc": ["query", "q"], "msg": "ensure this value has at most 10 characters", "type": "value_error.any_str.max_length"}]}
post ok: 201 {"name": "pen", "price": 1.5, "tags": []}
post missing: 422 {"detail": [{"loc": ["body", "name"], "msg": "field required", "type": "value_error.missing"}]}
post bad type: 422 {"detail": [{"loc": ["body", "price"], "msg": "value is not a valid float", "type": "type_error.float"}]}
header default: 200 {"token": "anon"}
header given: 200 {"token": "secret"}
boom: 418 {"detail": "teapot"}
not found: 404 {"detail": "Not Found"}
openapi paths: ['boom', 'items', 'items/{item_id}', 'whoami']
openapi version field: 3
post responses: ['201', '422']
component schemas: ['HTTPValidationError', 'Item', 'ValidationError']
```

## 2024 (fastapi 0.115 + pydantic 2.10)

Exit code: 0  |  1.46s  |  fastapi==0.115.6, pydantic==2.10.4, httpx==0.27.2

### stdout
```
get item: 200 {"item_id": 42, "q": "all"}
get item q: 200 {"item_id": 42, "q": "books"}
bad path type: 422 {"detail": [{"input": "notanint", "loc": ["path", "item_id"], "msg": "Input should be a valid integer, unable to parse string as an integer", "type": "int_parsing"}]}
long query: 422 {"detail": [{"ctx": {"max_length": 10}, "input": "xxxxxxxxxxxxxxxxxxxx", "loc": ["query", "q"], "msg": "String should have at most 10 characters", "type": "string_too_long"}]}
post ok: 201 {"name": "pen", "price": 1.5, "tags": []}
post missing: 422 {"detail": [{"input": {"price": 1.5}, "loc": ["body", "name"], "msg": "Field required", "type": "missing"}]}
post bad type: 422 {"detail": [{"input": "free", "loc": ["body", "price"], "msg": "Input should be a valid number, unable to parse string as a number", "type": "float_parsing"}]}
header default: 200 {"token": "anon"}
header given: 200 {"token": "secret"}
boom: 418 {"detail": "teapot"}
not found: 404 {"detail": "Not Found"}
openapi paths: ['boom', 'items', 'items/{item_id}', 'whoami']
openapi version field: 3
post responses: ['201', '422']
component schemas: ['HTTPValidationError', 'Item', 'ValidationError']
```

### stderr
```
/home/hatch/.cache/dep-time-machine/venvs/e3a612d3008bdd5e/lib/python3.12/site-packages/starlette/testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
  _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]]
```

## 2026 (fastapi 0.168 + pydantic latest)

Exit code: 0  |  2.0s  |  fastapi==0.168.5, httpx==0.29.0

### stdout
```
get item: 200 {"item_id": 42, "q": "all"}
get item q: 200 {"item_id": 42, "q": "books"}
bad path type: 422 {"detail": [{"input": "notanint", "loc": ["path", "item_id"], "msg": "Input should be a valid integer, unable to parse string as an integer", "type": "int_parsing"}]}
long query: 422 {"detail": [{"ctx": {"max_length": 10}, "input": "xxxxxxxxxxxxxxxxxxxx", "loc": ["query", "q"], "msg": "String should have at most 10 characters", "type": "string_too_long"}]}
post ok: 201 {"name": "pen", "price": 1.5, "tags": []}
post missing: 422 {"detail": [{"input": {"price": 1.5}, "loc": ["body", "name"], "msg": "Field required", "type": "missing"}]}
post bad type: 422 {"detail": [{"input": "free", "loc": ["body", "price"], "msg": "Input should be a valid number, unable to parse string as a number", "type": "float_parsing"}]}
header default: 200 {"token": "anon"}
header given: 200 {"token": "secret"}
boom: 418 {"detail": "teapot"}
not found: 404 {"detail": "Not Found"}
openapi paths: ['boom', 'items', 'items/{item_id}', 'whoami']
openapi version field: 3
post responses: ['201', '422']
component schemas: ['HTTPValidationError', 'Item', 'ValidationError']
```

### stderr
```
/home/hatch/.cache/dep-time-machine/venvs/5b924a65f0a325cc/lib/python3.12/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
  from starlette.testclient import TestClient as TestClient  # noqa
```

## Diffs (consecutive eras)

--- stdout: 2021 (fastapi 0.70 + pydantic 1.10) → 2024 (fastapi 0.115 + pydantic 2.10) ---
--- 2021 (fastapi 0.70 + pydantic 1.10) stdout
+++ 2024 (fastapi 0.115 + pydantic 2.10) stdout
@@ -1,10 +1,10 @@
 get item: 200 {"item_id": 42, "q": "all"}
 get item q: 200 {"item_id": 42, "q": "books"}
-bad path type: 422 {"detail": [{"loc": ["path", "item_id"], "msg": "value is not a valid integer", "type": "type_error.integer"}]}
-long query: 422 {"detail": [{"ctx": {"limit_value": 10}, "loc": ["query", "q"], "msg": "ensure this value has at most 10 characters", "type": "value_error.any_str.max_length"}]}
+bad path type: 422 {"detail": [{"input": "notanint", "loc": ["path", "item_id"], "msg": "Input should be a valid integer, unable to parse string as an integer", "type": "int_parsing"}]}
+long query: 422 {"detail": [{"ctx": {"max_length": 10}, "input": "xxxxxxxxxxxxxxxxxxxx", "loc": ["query", "q"], "msg": "String should have at most 10 characters", "type": "string_too_long"}]}
 post ok: 201 {"name": "pen", "price": 1.5, "tags": []}
-post missing: 422 {"detail": [{"loc": ["body", "name"], "msg": "field required", "type": "value_error.missing"}]}
-post bad type: 422 {"detail": [{"loc": ["body", "price"], "msg": "value is not a valid float", "type": "type_error.float"}]}
+post missing: 422 {"detail": [{"input": {"price": 1.5}, "loc": ["body", "name"], "msg": "Field required", "type": "missing"}]}
+post bad type: 422 {"detail": [{"input": "free", "loc": ["body", "price"], "msg": "Input should be a valid number, unable to parse string as a number", "type": "float_parsing"}]}
 header default: 200 {"token": "anon"}
 header given: 200 {"token": "secret"}
 boom: 418 {"detail": "teapot"}

--- stderr: 2021 (fastapi 0.70 + pydantic 1.10) → 2024 (fastapi 0.115 + pydantic 2.10) ---
--- 2021 (fastapi 0.70 + pydantic 1.10) stderr
+++ 2024 (fastapi 0.115 + pydantic 2.10) stderr
@@ -0,0 +1,2 @@
+<path>:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
+  _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]]

--- stdout: 2024 (fastapi 0.115 + pydantic 2.10) → 2026 (fastapi 0.168 + pydantic latest): identical ---

--- stderr: 2024 (fastapi 0.115 + pydantic 2.10) → 2026 (fastapi 0.168 + pydantic latest) ---
--- 2024 (fastapi 0.115 + pydantic 2.10) stderr
+++ 2026 (fastapi 0.168 + pydantic latest) stderr
@@ -1,2 +1,2 @@
-<path>:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
-  _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]]
+<path>:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
+  from starlette.testclient import TestClient as TestClient  # noqa

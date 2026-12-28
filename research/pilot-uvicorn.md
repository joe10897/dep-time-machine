# dep-time-machine report

Snippet: `research/probes/uvicorn_probe.py`  ·  Eras: `research/probes/eras_uvicorn.json`

# dep-time-machine results

## Summary

Era                   | Exit | Stdout  | Stderr  | Warnings | Time  | Installed      
--------------------- | ---- | ------- | ------- | -------- | ----- | ---------------
2021 (uvicorn 0.16.0) | 1    | 3 lines | 1 lines | 0        | 0.22s | uvicorn==0.16.0
2024 (uvicorn 0.34.0) | 1    | 3 lines | 1 lines | 0        | 0.18s | uvicorn==0.34.0
2026 (uvicorn 0.58.0) | 3    | 3 lines | 1 lines | 0        | 0.19s | uvicorn==0.58.0

## Warnings

No warnings captured in stderr.

## 2021 (uvicorn 0.16.0)

Exit code: 1  |  0.22s  |  uvicorn==0.16.0

### stdout
```
defaults: ('127.0.0.1', 8000, None, 'auto', 'auto', 'auto', 1, False)
defaults2: (True, True, True, 5, None)
forwarded_allow_ips: '127.0.0.1'
```

### stderr
```
ERROR:    Error loading ASGI app. Could not import module "no_such_module_xyz".
```

## 2024 (uvicorn 0.34.0)

Exit code: 1  |  0.18s  |  uvicorn==0.34.0

### stdout
```
defaults: ('127.0.0.1', 8000, None, 'auto', 'auto', 'auto', 1, False)
defaults2: (True, True, True, 5, None)
forwarded_allow_ips: '127.0.0.1'
```

### stderr
```
ERROR:    Error loading ASGI app. Could not import module "no_such_module_xyz".
```

## 2026 (uvicorn 0.58.0)

Exit code: 3  |  0.19s  |  uvicorn==0.58.0

### stdout
```
defaults: ('127.0.0.1', 8000, None, 'auto', 'auto', 'auto', 1, False)
defaults2: (True, True, True, 5, None)
forwarded_allow_ips: '127.0.0.1,::1'
```

### stderr
```
ERROR:    Error loading ASGI app. Could not import module "no_such_module_xyz".
```

## Diffs (consecutive eras)

--- stdout: 2021 (uvicorn 0.16.0) → 2024 (uvicorn 0.34.0): identical ---

--- stderr: 2021 (uvicorn 0.16.0) → 2024 (uvicorn 0.34.0): identical ---

--- stdout: 2024 (uvicorn 0.34.0) → 2026 (uvicorn 0.58.0) ---
--- 2024 (uvicorn 0.34.0) stdout
+++ 2026 (uvicorn 0.58.0) stdout
@@ -1,3 +1,3 @@
 defaults: ('127.0.0.1', 8000, None, 'auto', 'auto', 'auto', 1, False)
 defaults2: (True, True, True, 5, None)
-forwarded_allow_ips: '127.0.0.1'
+forwarded_allow_ips: '127.0.0.1,::1'

--- stderr: 2024 (uvicorn 0.34.0) → 2026 (uvicorn 0.58.0): identical ---

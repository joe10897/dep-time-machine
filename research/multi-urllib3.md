# dep-time-machine report

Snippet: `research/probes/urllib3_probe.py`  ·  Eras: `research/probes/eras_urllib3_multi.json`

# dep-time-machine results

## Summary

Era                        | Exit | Stdout  | Stderr  | Warnings | Time  | Installed       
-------------------------- | ---- | ------- | ------- | -------- | ----- | ----------------
v1_26_3 (urllib3 1.26.3)   | 1    | 0 lines | 8 lines | 0        | 0.14s | urllib3==1.26.3 
v1_26_7 (urllib3 1.26.7)   | 0    | 8 lines | 0 lines | 0        | 0.29s | urllib3==1.26.7 
v1_26_9 (urllib3 1.26.9)   | 0    | 8 lines | 0 lines | 0        | 0.15s | urllib3==1.26.9 
v1_26_12 (urllib3 1.26.12) | 0    | 8 lines | 0 lines | 0        | 0.2s  | urllib3==1.26.12
v1_26_15 (urllib3 1.26.15) | 0    | 8 lines | 0 lines | 0        | 0.31s | urllib3==1.26.15
v2_0_6 (urllib3 2.0.6)     | 0    | 8 lines | 0 lines | 0        | 0.19s | urllib3==2.0.6  
v2_2_1 (urllib3 2.2.1)     | 0    | 8 lines | 0 lines | 0        | 0.22s | urllib3==2.2.1  
v2_2_3 (urllib3 2.2.3)     | 0    | 8 lines | 0 lines | 0        | 0.3s  | urllib3==2.2.3  
v2_4_0 (urllib3 2.4.0)     | 0    | 8 lines | 0 lines | 0        | 0.45s | urllib3==2.4.0  
v2_6_0 (urllib3 2.6.0)     | 0    | 8 lines | 0 lines | 0        | 0.38s | urllib3==2.6.0  
v2_7_0 (urllib3 2.7.0)     | 0    | 8 lines | 0 lines | 0        | 0.39s | urllib3==2.7.0  
v2_8_1 (urllib3 2.8.1)     | 0    | 8 lines | 0 lines | 0        | 0.33s | urllib3==2.8.1  

## Warnings

No warnings captured in stderr.

## v1_26_3 (urllib3 1.26.3)

Exit code: 1  |  0.14s  |  urllib3==1.26.3

### stdout
```

```

### stderr
```
Traceback (most recent call last):
  File "/home/hatch/workspace/proactivity/dep-time-machine/research/probes/urllib3_probe.py", line 2, in <module>
    import urllib3
  File "/home/hatch/.cache/dep-time-machine/venvs/76cfde2ca095010e/lib/python3.12/site-packages/urllib3/__init__.py", line 11, in <module>
    from . import exceptions
  File "/home/hatch/.cache/dep-time-machine/venvs/76cfde2ca095010e/lib/python3.12/site-packages/urllib3/exceptions.py", line 3, in <module>
    from .packages.six.moves.http_client import IncompleteRead as httplib_IncompleteRead
ModuleNotFoundError: No module named 'urllib3.packages.six.moves'
```

## v1_26_7 (urllib3 1.26.7)

Exit code: 0  |  0.29s  |  urllib3==1.26.7

### stdout
```
parsed: https example.com 8443 /path q=1 frag user:pass
parsed2: http example.com None /Path
retry total: 3 backoff: [0, 0]
retry forcelist: [500, 502] respect retry-after: True
timeout: 2.0 5.0 None
headers: [('authorization', 'Basic dXNlcjpwYXNz'), ('connection', 'keep-alive')]
bad url raises: LocationParseError Failed to parse: http://[invalid
pool num_pools: 4 0
```

## v1_26_9 (urllib3 1.26.9)

Exit code: 0  |  0.15s  |  urllib3==1.26.9

### stdout
```
parsed: https example.com 8443 /path q=1 frag user:pass
parsed2: http example.com None /Path
retry total: 3 backoff: [0, 0]
retry forcelist: [500, 502] respect retry-after: True
timeout: 2.0 5.0 None
headers: [('authorization', 'Basic dXNlcjpwYXNz'), ('connection', 'keep-alive')]
bad url raises: LocationParseError Failed to parse: http://[invalid
pool num_pools: 4 0
```

## v1_26_12 (urllib3 1.26.12)

Exit code: 0  |  0.2s  |  urllib3==1.26.12

### stdout
```
parsed: https example.com 8443 /path q=1 frag user:pass
parsed2: http example.com None /Path
retry total: 3 backoff: [0, 0]
retry forcelist: [500, 502] respect retry-after: True
timeout: 2.0 5.0 None
headers: [('authorization', 'Basic dXNlcjpwYXNz'), ('connection', 'keep-alive')]
bad url raises: LocationParseError Failed to parse: http://[invalid
pool num_pools: 4 0
```

## v1_26_15 (urllib3 1.26.15)

Exit code: 0  |  0.31s  |  urllib3==1.26.15

### stdout
```
parsed: https example.com 8443 /path q=1 frag user:pass
parsed2: http example.com None /Path
retry total: 3 backoff: [0, 0]
retry forcelist: [500, 502] respect retry-after: True
timeout: 2.0 5.0 None
headers: [('authorization', 'Basic dXNlcjpwYXNz'), ('connection', 'keep-alive')]
bad url raises: LocationParseError Failed to parse: http://[invalid
pool num_pools: 4 0
```

## v2_0_6 (urllib3 2.0.6)

Exit code: 0  |  0.19s  |  urllib3==2.0.6

### stdout
```
parsed: https example.com 8443 /path q=1 frag user:pass
parsed2: http example.com None /Path
retry total: 3 backoff: [0, 0]
retry forcelist: [500, 502] respect retry-after: True
timeout: 2.0 5.0 None
headers: [('authorization', 'Basic dXNlcjpwYXNz'), ('connection', 'keep-alive')]
bad url raises: LocationParseError Failed to parse: http://[invalid
pool num_pools: 4 0
```

## v2_2_1 (urllib3 2.2.1)

Exit code: 0  |  0.22s  |  urllib3==2.2.1

### stdout
```
parsed: https example.com 8443 /path q=1 frag user:pass
parsed2: http example.com None /Path
retry total: 3 backoff: [0, 0]
retry forcelist: [500, 502] respect retry-after: True
timeout: 2.0 5.0 None
headers: [('authorization', 'Basic dXNlcjpwYXNz'), ('connection', 'keep-alive')]
bad url raises: LocationParseError Failed to parse: http://[invalid
pool num_pools: 4 0
```

## v2_2_3 (urllib3 2.2.3)

Exit code: 0  |  0.3s  |  urllib3==2.2.3

### stdout
```
parsed: https example.com 8443 /path q=1 frag user:pass
parsed2: http example.com None /Path
retry total: 3 backoff: [0, 0]
retry forcelist: [500, 502] respect retry-after: True
timeout: 2.0 5.0 None
headers: [('authorization', 'Basic dXNlcjpwYXNz'), ('connection', 'keep-alive')]
bad url raises: LocationParseError Failed to parse: http://[invalid
pool num_pools: 4 0
```

## v2_4_0 (urllib3 2.4.0)

Exit code: 0  |  0.45s  |  urllib3==2.4.0

### stdout
```
parsed: https example.com 8443 /path q=1 frag user:pass
parsed2: http example.com None /Path
retry total: 3 backoff: [0, 0]
retry forcelist: [500, 502] respect retry-after: True
timeout: 2.0 5.0 None
headers: [('authorization', 'Basic dXNlcjpwYXNz'), ('connection', 'keep-alive')]
bad url raises: LocationParseError Failed to parse: http://[invalid
pool num_pools: 4 0
```

## v2_6_0 (urllib3 2.6.0)

Exit code: 0  |  0.38s  |  urllib3==2.6.0

### stdout
```
parsed: https example.com 8443 /path q=1 frag user:pass
parsed2: http example.com None /Path
retry total: 3 backoff: [0, 0]
retry forcelist: [500, 502] respect retry-after: True
timeout: 2.0 5.0 None
headers: [('authorization', 'Basic dXNlcjpwYXNz'), ('connection', 'keep-alive')]
bad url raises: LocationParseError Failed to parse: http://[invalid
pool num_pools: 4 0
```

## v2_7_0 (urllib3 2.7.0)

Exit code: 0  |  0.39s  |  urllib3==2.7.0

### stdout
```
parsed: https example.com 8443 /path q=1 frag user:pass
parsed2: http example.com None /Path
retry total: 3 backoff: [0, 0]
retry forcelist: [500, 502] respect retry-after: True
timeout: 2.0 5.0 None
headers: [('authorization', 'Basic dXNlcjpwYXNz'), ('connection', 'keep-alive')]
bad url raises: LocationParseError Failed to parse: http://[invalid
pool num_pools: 4 0
```

## v2_8_1 (urllib3 2.8.1)

Exit code: 0  |  0.33s  |  urllib3==2.8.1

### stdout
```
parsed: https example.com 8443 /path q=1 frag user:pass
parsed2: http example.com None /Path
retry total: 3 backoff: [0, 0]
retry forcelist: [500, 502] respect retry-after: True
timeout: 2.0 5.0 None
headers: [('authorization', 'Basic dXNlcjpwYXNz'), ('connection', 'keep-alive')]
bad url raises: LocationParseError Failed to parse: '[invalid' is not a valid host or port
pool num_pools: 4 0
```

## Diffs (consecutive eras)

--- stdout: v1_26_3 (urllib3 1.26.3) → v1_26_7 (urllib3 1.26.7) ---
--- v1_26_3 (urllib3 1.26.3) stdout
+++ v1_26_7 (urllib3 1.26.7) stdout
@@ -0,0 +1,8 @@
+parsed: https example.com 8443 <path> q=1 frag user:pass
+parsed2: http example.com None <path>
+retry total: 3 backoff: [0, 0]
+retry forcelist: [500, 502] respect retry-after: True
+timeout: 2.0 5.0 None
+headers: [('authorization', 'Basic dXNlcjpwYXNz'), ('connection', 'keep-alive')]
+bad url raises: LocationParseError Failed to parse: http://[invalid
+pool num_pools: 4 0

--- stderr: v1_26_3 (urllib3 1.26.3) → v1_26_7 (urllib3 1.26.7) ---
--- v1_26_3 (urllib3 1.26.3) stderr
+++ v1_26_7 (urllib3 1.26.7) stderr
@@ -1,8 +0,0 @@
-Traceback (most recent call last):
-  File "<path>/urllib3_probe.py", line 2, in <module>
-    import urllib3
-  File "<path>/__init__.py", line 11, in <module>
-    from . import exceptions
-  File "<path>/exceptions.py", line 3, in <module>
-    from .packages.six.moves.http_client import IncompleteRead as httplib_IncompleteRead
-ModuleNotFoundError: No module named 'urllib3.packages.six.moves'

--- stdout: v1_26_7 (urllib3 1.26.7) → v1_26_9 (urllib3 1.26.9): identical ---

--- stderr: v1_26_7 (urllib3 1.26.7) → v1_26_9 (urllib3 1.26.9): identical ---

--- stdout: v1_26_9 (urllib3 1.26.9) → v1_26_12 (urllib3 1.26.12): identical ---

--- stderr: v1_26_9 (urllib3 1.26.9) → v1_26_12 (urllib3 1.26.12): identical ---

--- stdout: v1_26_12 (urllib3 1.26.12) → v1_26_15 (urllib3 1.26.15): identical ---

--- stderr: v1_26_12 (urllib3 1.26.12) → v1_26_15 (urllib3 1.26.15): identical ---

--- stdout: v1_26_15 (urllib3 1.26.15) → v2_0_6 (urllib3 2.0.6): identical ---

--- stderr: v1_26_15 (urllib3 1.26.15) → v2_0_6 (urllib3 2.0.6): identical ---

--- stdout: v2_0_6 (urllib3 2.0.6) → v2_2_1 (urllib3 2.2.1): identical ---

--- stderr: v2_0_6 (urllib3 2.0.6) → v2_2_1 (urllib3 2.2.1): identical ---

--- stdout: v2_2_1 (urllib3 2.2.1) → v2_2_3 (urllib3 2.2.3): identical ---

--- stderr: v2_2_1 (urllib3 2.2.1) → v2_2_3 (urllib3 2.2.3): identical ---

--- stdout: v2_2_3 (urllib3 2.2.3) → v2_4_0 (urllib3 2.4.0): identical ---

--- stderr: v2_2_3 (urllib3 2.2.3) → v2_4_0 (urllib3 2.4.0): identical ---

--- stdout: v2_4_0 (urllib3 2.4.0) → v2_6_0 (urllib3 2.6.0): identical ---

--- stderr: v2_4_0 (urllib3 2.4.0) → v2_6_0 (urllib3 2.6.0): identical ---

--- stdout: v2_6_0 (urllib3 2.6.0) → v2_7_0 (urllib3 2.7.0): identical ---

--- stderr: v2_6_0 (urllib3 2.6.0) → v2_7_0 (urllib3 2.7.0): identical ---

--- stdout: v2_7_0 (urllib3 2.7.0) → v2_8_1 (urllib3 2.8.1) ---
--- v2_7_0 (urllib3 2.7.0) stdout
+++ v2_8_1 (urllib3 2.8.1) stdout
@@ -4,5 +4,5 @@
 retry forcelist: [500, 502] respect retry-after: True
 timeout: 2.0 5.0 None
 headers: [('authorization', 'Basic dXNlcjpwYXNz'), ('connection', 'keep-alive')]
-bad url raises: LocationParseError Failed to parse: http://[invalid
+bad url raises: LocationParseError Failed to parse: '[invalid' is not a valid host or port
 pool num_pools: 4 0

--- stderr: v2_7_0 (urllib3 2.7.0) → v2_8_1 (urllib3 2.8.1): identical ---

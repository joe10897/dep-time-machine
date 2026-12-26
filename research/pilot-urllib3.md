# dep-time-machine report

Snippet: `research/probes/urllib3_probe.py`  ·  Eras: `research/probes/eras_urllib3.json`

# dep-time-machine results

## Summary

Era                 | Exit | Stdout  | Stderr  | Warnings | Time  | Installed      
------------------- | ---- | ------- | ------- | -------- | ----- | ---------------
2021 (urllib3 1.26) | 0    | 8 lines | 0 lines | 0        | 0.23s | urllib3==1.26.7
2024 (urllib3 2.3)  | 0    | 8 lines | 0 lines | 0        | 0.19s | urllib3==2.3.0 
2026 (urllib3 2.8)  | 0    | 8 lines | 0 lines | 0        | 0.38s | urllib3==2.8.1 

## Warnings

No warnings captured in stderr.

## 2021 (urllib3 1.26)

Exit code: 0  |  0.23s  |  urllib3==1.26.7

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

## 2024 (urllib3 2.3)

Exit code: 0  |  0.19s  |  urllib3==2.3.0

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

## 2026 (urllib3 2.8)

Exit code: 0  |  0.38s  |  urllib3==2.8.1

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

--- stdout: 2021 (urllib3 1.26) → 2024 (urllib3 2.3): identical ---

--- stderr: 2021 (urllib3 1.26) → 2024 (urllib3 2.3): identical ---

--- stdout: 2024 (urllib3 2.3) → 2026 (urllib3 2.8) ---
--- 2024 (urllib3 2.3) stdout
+++ 2026 (urllib3 2.8) stdout
@@ -4,5 +4,5 @@
 retry forcelist: [500, 502] respect retry-after: True
 timeout: 2.0 5.0 None
 headers: [('authorization', 'Basic dXNlcjpwYXNz'), ('connection', 'keep-alive')]
-bad url raises: LocationParseError Failed to parse: http://[invalid
+bad url raises: LocationParseError Failed to parse: '[invalid' is not a valid host or port
 pool num_pools: 4 0

--- stderr: 2024 (urllib3 2.3) → 2026 (urllib3 2.8): identical ---

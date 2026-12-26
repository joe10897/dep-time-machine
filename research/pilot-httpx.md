# dep-time-machine report

Snippet: `research/probes/httpx_probe.py`  ·  Eras: `research/probes/eras_httpx.json`

# dep-time-machine results

## Summary

Era               | Exit | Stdout   | Stderr  | Warnings | Time  | Installed    
----------------- | ---- | -------- | ------- | -------- | ----- | -------------
2021 (httpx 0.21) | 0    | 12 lines | 2 lines | 1        | 0.32s | httpx==0.21.1
2024 (httpx 0.27) | 0    | 12 lines | 0 lines | 0        | 0.31s | httpx==0.27.2
2026 (httpx 0.29) | 0    | 12 lines | 0 lines | 0        | 0.21s | httpx==0.29.0

## Warnings

- 2021 (httpx 0.21): 1 warning(s) (DeprecationWarning x1)
  - DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13
- 2024 (httpx 0.27): no warnings
- 2026 (httpx 0.29): no warnings
- Gone in 2024 (httpx 0.27): DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13

## 2021 (httpx 0.21)

Exit code: 0  |  0.32s  |  httpx==0.21.1

### stdout
```
json: 200 {'ok': True, 'items': [3, 1, 2]}
json content-type: application/json
echo: 201 'hello httpx' yes
url: https://example.com/search?q=a+b%26c&page=2
url host/path: example.com /search
header lookup: text/plain 1
default UA present: True
404: 404 'nope'
raise_for_status: HTTPStatusError Client error '404 Not Found' for url 'https://example.com/missing'
For more information ch
timeout default: Timeout(timeout=5.0)
invalid url: no error
```

### stderr
```
/home/hatch/.cache/dep-time-machine/venvs/c5ee4887861935ba/lib/python3.12/site-packages/httpx/_models.py:1: DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13
  import cgi
```

## 2024 (httpx 0.27)

Exit code: 0  |  0.31s  |  httpx==0.27.2

### stdout
```
json: 200 {'ok': True, 'items': [3, 1, 2]}
json content-type: application/json
echo: 201 'hello httpx' yes
url: https://example.com/search?q=a%20b%26c&page=2
url host/path: example.com /search
header lookup: text/plain 1
default UA present: True
404: 404 'nope'
raise_for_status: HTTPStatusError Client error '404 Not Found' for url 'https://example.com/missing'
For more information ch
timeout default: Timeout(timeout=5.0)
invalid url: no error
```

## 2026 (httpx 0.29)

Exit code: 0  |  0.21s  |  httpx==0.29.0

### stdout
```
json: 200 {'ok': True, 'items': [3, 1, 2]}
json content-type: application/json
echo: 201 'hello httpx' yes
url: https://example.com/search?q=a+b%26c&page=2
url host/path: example.com /search
header lookup: text/plain 1
default UA present: True
404: 404 'nope'
raise_for_status: HTTPStatusError Client error '404 Not Found' for url 'https://example.com/missing'
For more information ch
timeout default: Timeout(timeout=5.0)
invalid url: no error
```

## Diffs (consecutive eras)

--- stdout: 2021 (httpx 0.21) → 2024 (httpx 0.27) ---
--- 2021 (httpx 0.21) stdout
+++ 2024 (httpx 0.27) stdout
@@ -1,7 +1,7 @@
 json: 200 {'ok': True, 'items': [3, 1, 2]}
 json content-type: application<path>
 echo: 201 'hello httpx' yes
-url: https://example.com/search?q=a+b%26c&page=2
+url: https://example.com/search?q=a%20b%26c&page=2
 url host/path: example.com <path>
 header lookup: text<path> 1
 default UA present: True

--- stderr: 2021 (httpx 0.21) → 2024 (httpx 0.27) ---
--- 2021 (httpx 0.21) stderr
+++ 2024 (httpx 0.27) stderr
@@ -1,2 +0,0 @@
-<path>:1: DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13
-  import cgi

--- stdout: 2024 (httpx 0.27) → 2026 (httpx 0.29) ---
--- 2024 (httpx 0.27) stdout
+++ 2026 (httpx 0.29) stdout
@@ -1,7 +1,7 @@
 json: 200 {'ok': True, 'items': [3, 1, 2]}
 json content-type: application<path>
 echo: 201 'hello httpx' yes
-url: https://example.com/search?q=a%20b%26c&page=2
+url: https://example.com/search?q=a+b%26c&page=2
 url host/path: example.com <path>
 header lookup: text<path> 1
 default UA present: True

--- stderr: 2024 (httpx 0.27) → 2026 (httpx 0.29): identical ---

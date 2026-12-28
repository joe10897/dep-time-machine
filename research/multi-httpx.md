# dep-time-machine report

Snippet: `research/probes/httpx_probe.py`  ·  Eras: `research/probes/eras_httpx_multi.json`

# dep-time-machine results

## Summary

Era                    | Exit | Stdout   | Stderr  | Warnings | Time  | Installed    
---------------------- | ---- | -------- | ------- | -------- | ----- | -------------
v0_17_0 (httpx 0.17.0) | 0    | 12 lines | 2 lines | 1        | 0.31s | httpx==0.17.0
v0_19_0 (httpx 0.19.0) | 0    | 12 lines | 2 lines | 1        | 0.25s | httpx==0.19.0
v0_22_0 (httpx 0.22.0) | 0    | 12 lines | 2 lines | 1        | 0.6s  | httpx==0.22.0
v0_23_1 (httpx 0.23.1) | 0    | 12 lines | 0 lines | 0        | 0.57s | httpx==0.23.1
v0_24_0 (httpx 0.24.0) | 0    | 12 lines | 0 lines | 0        | 0.66s | httpx==0.24.0
v0_25_1 (httpx 0.25.1) | 0    | 12 lines | 0 lines | 0        | 0.43s | httpx==0.25.1
v0_27_0 (httpx 0.27.0) | 0    | 12 lines | 0 lines | 0        | 0.4s  | httpx==0.27.0
v0_27_1 (httpx 0.27.1) | 0    | 12 lines | 0 lines | 0        | 0.43s | httpx==0.27.1
v0_27_2 (httpx 0.27.2) | 0    | 12 lines | 0 lines | 0        | 0.45s | httpx==0.27.2
v0_28_0 (httpx 0.28.0) | 0    | 12 lines | 0 lines | 0        | 0.3s  | httpx==0.28.0
v0_28_1 (httpx 0.28.1) | 0    | 12 lines | 0 lines | 0        | 0.32s | httpx==0.28.1
v0_29_0 (httpx 0.29.0) | 0    | 12 lines | 0 lines | 0        | 0.34s | httpx==0.29.0

## Warnings

- v0_17_0 (httpx 0.17.0): 1 warning(s) (DeprecationWarning x1)
  - DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13
- v0_19_0 (httpx 0.19.0): 1 warning(s) (DeprecationWarning x1)
  - DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13
- v0_22_0 (httpx 0.22.0): 1 warning(s) (DeprecationWarning x1)
  - DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13
- v0_23_1 (httpx 0.23.1): no warnings
- v0_24_0 (httpx 0.24.0): no warnings
- v0_25_1 (httpx 0.25.1): no warnings
- v0_27_0 (httpx 0.27.0): no warnings
- v0_27_1 (httpx 0.27.1): no warnings
- v0_27_2 (httpx 0.27.2): no warnings
- v0_28_0 (httpx 0.28.0): no warnings
- v0_28_1 (httpx 0.28.1): no warnings
- v0_29_0 (httpx 0.29.0): no warnings
- Gone in v0_23_1 (httpx 0.23.1): DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13

## v0_17_0 (httpx 0.17.0)

Exit code: 0  |  0.31s  |  httpx==0.17.0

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
raise_for_status: HTTPStatusError 404 Client Error: Not Found for url: https://example.com/missing
For more information chec
timeout default: Timeout(timeout=5.0)
invalid url: no error
```

### stderr
```
/home/hatch/.cache/dep-time-machine/venvs/79d8d5cd538b996d/lib/python3.12/site-packages/httpx/_models.py:1: DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13
  import cgi
```

## v0_19_0 (httpx 0.19.0)

Exit code: 0  |  0.25s  |  httpx==0.19.0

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
raise_for_status: HTTPStatusError 404 Client Error: Not Found for url: https://example.com/missing
For more information chec
timeout default: Timeout(timeout=5.0)
invalid url: no error
```

### stderr
```
/home/hatch/.cache/dep-time-machine/venvs/8376923f8b5421c9/lib/python3.12/site-packages/httpx/_models.py:1: DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13
  import cgi
```

## v0_22_0 (httpx 0.22.0)

Exit code: 0  |  0.6s  |  httpx==0.22.0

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
/home/hatch/.cache/dep-time-machine/venvs/d640abd8c756134c/lib/python3.12/site-packages/httpx/_models.py:1: DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13
  import cgi
```

## v0_23_1 (httpx 0.23.1)

Exit code: 0  |  0.57s  |  httpx==0.23.1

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

## v0_24_0 (httpx 0.24.0)

Exit code: 0  |  0.66s  |  httpx==0.24.0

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

## v0_25_1 (httpx 0.25.1)

Exit code: 0  |  0.43s  |  httpx==0.25.1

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

## v0_27_0 (httpx 0.27.0)

Exit code: 0  |  0.4s  |  httpx==0.27.0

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

## v0_27_1 (httpx 0.27.1)

Exit code: 0  |  0.43s  |  httpx==0.27.1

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

## v0_27_2 (httpx 0.27.2)

Exit code: 0  |  0.45s  |  httpx==0.27.2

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

## v0_28_0 (httpx 0.28.0)

Exit code: 0  |  0.3s  |  httpx==0.28.0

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

## v0_28_1 (httpx 0.28.1)

Exit code: 0  |  0.32s  |  httpx==0.28.1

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

## v0_29_0 (httpx 0.29.0)

Exit code: 0  |  0.34s  |  httpx==0.29.0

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

--- stdout: v0_17_0 (httpx 0.17.0) → v0_19_0 (httpx 0.19.0): identical ---

--- stderr: v0_17_0 (httpx 0.17.0) → v0_19_0 (httpx 0.19.0): identical ---

--- stdout: v0_19_0 (httpx 0.19.0) → v0_22_0 (httpx 0.22.0) ---
--- v0_19_0 (httpx 0.19.0) stdout
+++ v0_22_0 (httpx 0.22.0) stdout
@@ -6,7 +6,7 @@
 header lookup: text<path> 1
 default UA present: True
 404: 404 'nope'
-raise_for_status: HTTPStatusError 404 Client Error: Not Found for url: https://example.com/missing
-For more information chec
+raise_for_status: HTTPStatusError Client error '404 Not Found' for url 'https://example.com/missing'
+For more information ch
 timeout default: Timeout(timeout=5.0)
 invalid url: no error

--- stderr: v0_19_0 (httpx 0.19.0) → v0_22_0 (httpx 0.22.0): identical ---

--- stdout: v0_22_0 (httpx 0.22.0) → v0_23_1 (httpx 0.23.1): identical ---

--- stderr: v0_22_0 (httpx 0.22.0) → v0_23_1 (httpx 0.23.1) ---
--- v0_22_0 (httpx 0.22.0) stderr
+++ v0_23_1 (httpx 0.23.1) stderr
@@ -1,2 +0,0 @@
-<path>:1: DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13
-  import cgi

--- stdout: v0_23_1 (httpx 0.23.1) → v0_24_0 (httpx 0.24.0) ---
--- v0_23_1 (httpx 0.23.1) stdout
+++ v0_24_0 (httpx 0.24.0) stdout
@@ -1,7 +1,7 @@
 json: 200 {'ok': True, 'items': [3, 1, 2]}
 json content-type: application<path>
 echo: 201 'hello httpx' yes
-url: https://example.com/search?q=a+b%26c&page=2
+url: https://example.com/search?q=a%20b%26c&page=2
 url host/path: example.com <path>
 header lookup: text<path> 1
 default UA present: True

--- stderr: v0_23_1 (httpx 0.23.1) → v0_24_0 (httpx 0.24.0): identical ---

--- stdout: v0_24_0 (httpx 0.24.0) → v0_25_1 (httpx 0.25.1): identical ---

--- stderr: v0_24_0 (httpx 0.24.0) → v0_25_1 (httpx 0.25.1): identical ---

--- stdout: v0_25_1 (httpx 0.25.1) → v0_27_0 (httpx 0.27.0): identical ---

--- stderr: v0_25_1 (httpx 0.25.1) → v0_27_0 (httpx 0.27.0): identical ---

--- stdout: v0_27_0 (httpx 0.27.0) → v0_27_1 (httpx 0.27.1): identical ---

--- stderr: v0_27_0 (httpx 0.27.0) → v0_27_1 (httpx 0.27.1): identical ---

--- stdout: v0_27_1 (httpx 0.27.1) → v0_27_2 (httpx 0.27.2): identical ---

--- stderr: v0_27_1 (httpx 0.27.1) → v0_27_2 (httpx 0.27.2): identical ---

--- stdout: v0_27_2 (httpx 0.27.2) → v0_28_0 (httpx 0.28.0) ---
--- v0_27_2 (httpx 0.27.2) stdout
+++ v0_28_0 (httpx 0.28.0) stdout
@@ -1,7 +1,7 @@
 json: 200 {'ok': True, 'items': [3, 1, 2]}
 json content-type: application<path>
 echo: 201 'hello httpx' yes
-url: https://example.com/search?q=a%20b%26c&page=2
+url: https://example.com/search?q=a+b%26c&page=2
 url host/path: example.com <path>
 header lookup: text<path> 1
 default UA present: True

--- stderr: v0_27_2 (httpx 0.27.2) → v0_28_0 (httpx 0.28.0): identical ---

--- stdout: v0_28_0 (httpx 0.28.0) → v0_28_1 (httpx 0.28.1): identical ---

--- stderr: v0_28_0 (httpx 0.28.0) → v0_28_1 (httpx 0.28.1): identical ---

--- stdout: v0_28_1 (httpx 0.28.1) → v0_29_0 (httpx 0.29.0): identical ---

--- stderr: v0_28_1 (httpx 0.28.1) → v0_29_0 (httpx 0.29.0): identical ---

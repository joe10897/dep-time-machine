# dep-time-machine report

Snippet: `research/probes/starlette_probe.py`  ·  Eras: `research/probes/eras_starlette.json`

# dep-time-machine results

## Summary

Era                     | Exit | Stdout   | Stderr  | Warnings | Time  | Installed        
----------------------- | ---- | -------- | ------- | -------- | ----- | -----------------
2021 (starlette 0.17.1) | 0    | 13 lines | 0 lines | 0        | 0.28s | starlette==0.17.1
2024 (starlette 0.45.1) | 0    | 13 lines | 0 lines | 0        | 0.19s | starlette==0.45.1
2026 (starlette 1.11.2) | 0    | 13 lines | 2 lines | 1        | 0.25s | starlette==1.11.2

## Warnings

- 2021 (starlette 0.17.1): no warnings
- 2024 (starlette 0.45.1): no warnings
- 2026 (starlette 1.11.2): 1 warning(s) (StarletteDeprecationWarning x1)
  - StarletteDeprecationWarning: 'HTTP_422_UNPROCESSABLE_ENTITY' is deprecated. Use 'HTTP_422_UNPROCESSABLE_CONTENT' instead.
- New in 2026 (starlette 1.11.2): StarletteDeprecationWarning: 'HTTP_422_UNPROCESSABLE_ENTITY' is deprecated. Use 'HTTP_422_UNPROCESSABLE_CONTENT' instead.

## 2021 (starlette 0.17.1)

Exit code: 0  |  0.28s  |  starlette==0.17.1

### stdout
```
json: (200, b'{"b":1,"a":[1,2]}', 'application/json', '17')
text: (200, b'hello', 'text/plain; charset=utf-8')
redirect: (307, '/new%20place')
http exc: (404, 'Not Found')
http exc 422: 'Unprocessable Entity'
422 const old: True
422 const new: False
url: ('https', 'example.com', 8443, ['', 'a', 'b'], 'q=hello world&x=1')
bad port: ValueError Port could not be cast to integer value as 'notaport'
query: ('2', ['1', '2'], 'hello world', '', 'dflt')
headers: ('text/plain', '1', ['content-type', 'x-test'])
url_path_for: ['', 'users', '42']
bad url_path_for: NoMatchFound 
```

## 2024 (starlette 0.45.1)

Exit code: 0  |  0.19s  |  starlette==0.45.1

### stdout
```
json: (200, b'{"b":1,"a":[1,2]}', 'application/json', '17')
text: (200, b'hello', 'text/plain; charset=utf-8')
redirect: (307, '/new%20place')
http exc: (404, 'Not Found')
http exc 422: 'Unprocessable Entity'
422 const old: True
422 const new: False
url: ('https', 'example.com', 8443, ['', 'a', 'b'], 'q=hello world&x=1')
bad port: ValueError Port could not be cast to integer value as 'notaport'
query: ('2', ['1', '2'], 'hello world', '', 'dflt')
headers: ('text/plain', '1', ['content-type', 'x-test'])
url_path_for: ['', 'users', '42']
bad url_path_for: NoMatchFound No route exists for name "nope" and params "".
```

## 2026 (starlette 1.11.2)

Exit code: 0  |  0.25s  |  starlette==1.11.2

### stdout
```
json: (200, b'{"b":1,"a":[1,2]}', 'application/json', '17')
text: (200, b'hello', 'text/plain; charset=utf-8')
redirect: (307, '/new%20place')
http exc: (404, 'Not Found')
http exc 422: 'Unprocessable Entity'
422 const old: True
422 const new: True
url: ('https', 'example.com', 8443, ['', 'a', 'b'], 'q=hello world&x=1')
bad port: ValueError Port could not be cast to integer value as 'notaport'
query: ('2', ['1', '2'], 'hello world', '', 'dflt')
headers: ('text/plain', '1', ['content-type', 'x-test'])
url_path_for: ['', 'users', '42']
bad url_path_for: NoMatchFound No route exists for name "nope" and params "".
```

### stderr
```
/home/hatch/workspace/proactivity/dep-time-machine/research/probes/starlette_probe.py:11: StarletteDeprecationWarning: 'HTTP_422_UNPROCESSABLE_ENTITY' is deprecated. Use 'HTTP_422_UNPROCESSABLE_CONTENT' instead.
  print(label, repr(fn()))
```

## Diffs (consecutive eras)

--- stdout: 2021 (starlette 0.17.1) → 2024 (starlette 0.45.1) ---
--- 2021 (starlette 0.17.1) stdout
+++ 2024 (starlette 0.45.1) stdout
@@ -10,4 +10,4 @@
 query: ('2', ['1', '2'], 'hello world', '', 'dflt')
 headers: ('text/plain', '1', ['content-type', 'x-test'])
 url_path_for: ['', 'users', '42']
-bad url_path_for: NoMatchFound 
+bad url_path_for: NoMatchFound No route exists for name "nope" and params "".

--- stderr: 2021 (starlette 0.17.1) → 2024 (starlette 0.45.1): identical ---

--- stdout: 2024 (starlette 0.45.1) → 2026 (starlette 1.11.2) ---
--- 2024 (starlette 0.45.1) stdout
+++ 2026 (starlette 1.11.2) stdout
@@ -4,7 +4,7 @@
 http exc: (404, 'Not Found')
 http exc 422: 'Unprocessable Entity'
 422 const old: True
-422 const new: False
+422 const new: True
 url: ('https', 'example.com', 8443, ['', 'a', 'b'], 'q=hello world&x=1')
 bad port: ValueError Port could not be cast to integer value as 'notaport'
 query: ('2', ['1', '2'], 'hello world', '', 'dflt')

--- stderr: 2024 (starlette 0.45.1) → 2026 (starlette 1.11.2) ---
--- 2024 (starlette 0.45.1) stderr
+++ 2026 (starlette 1.11.2) stderr
@@ -0,0 +1,2 @@
+<path>:11: StarletteDeprecationWarning: 'HTTP_422_UNPROCESSABLE_ENTITY' is deprecated. Use 'HTTP_422_UNPROCESSABLE_CONTENT' instead.
+  print(label, repr(fn()))

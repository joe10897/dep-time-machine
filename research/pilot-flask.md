# dep-time-machine report

Snippet: `research/probes/flask_probe.py`  ·  Eras: `research/probes/eras_flask.json`

# dep-time-machine results

## Summary

Era              | Exit | Stdout  | Stderr   | Warnings | Time  | Installed                    
---------------- | ---- | ------- | -------- | -------- | ----- | -----------------------------
2021 (flask 2.0) | 0    | 9 lines | 14 lines | 7        | 0.9s  | flask==2.0.2, werkzeug==2.0.3
2024 (flask 3.0) | 0    | 9 lines | 0 lines  | 0        | 1.02s | flask==3.0.3                 
2026 (flask 3.1) | 0    | 9 lines | 0 lines  | 0        | 1.0s  | flask==3.1.3                 

## Warnings

- 2021 (flask 2.0): 7 warning(s) (DeprecationWarning x7)
  - DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
  - DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  - DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
- 2024 (flask 3.0): no warnings
- 2026 (flask 3.1): no warnings
- Gone in 2024 (flask 3.0): DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
- Gone in 2024 (flask 3.0): DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
- Gone in 2024 (flask 3.0): DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead

## 2021 (flask 2.0)

Exit code: 0  |  0.9s  |  flask==2.0.2, werkzeug==2.0.3

### stdout
```
index: 200 'hello flask'
index content-type: text/html; charset=utf-8
user: 200 '{"name":"ada","upper":"ADA"}\n'
url_for user:  / user / ada%20lovelace
echo: 201 '{"received":{"items":["b","a"],"n":42}}\n'
redirect: 302 http://localhost/
404: 404 '{"error":"not found","path":" / missing / page"}\n'
405: 405 GET, HEAD, OPTIONS
bad json: 201 '{"received":null}\n'
```

### stderr
```
/home/hatch/.cache/dep-time-machine/venvs/167349f844e48fd3/lib/python3.12/site-packages/flask/scaffold.py:810: DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
  loader = pkgutil.get_loader(root_mod_name)
/home/hatch/.cache/dep-time-machine/venvs/167349f844e48fd3/lib/python3.12/site-packages/werkzeug/routing.py:1010: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  parts = parts or [ast.Str("")]
/home/hatch/.cache/dep-time-machine/venvs/167349f844e48fd3/lib/python3.12/site-packages/werkzeug/routing.py:1007: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  _convert(elem) if is_dynamic else ast.Str(s=elem)
/usr/lib/python3.12/ast.py:587: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
  return Constant(*args, **kwargs)
/home/hatch/.cache/dep-time-machine/venvs/167349f844e48fd3/lib/python3.12/site-packages/werkzeug/routing.py:1014: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  if isinstance(p, ast.Str) and isinstance(ret[-1], ast.Str):
/home/hatch/.cache/dep-time-machine/venvs/167349f844e48fd3/lib/python3.12/site-packages/werkzeug/routing.py:1015: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
  ret[-1] = ast.Str(ret[-1].s + p.s)
/home/hatch/.cache/dep-time-machine/venvs/167349f844e48fd3/lib/python3.12/site-packages/werkzeug/routing.py:1015: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  ret[-1] = ast.Str(ret[-1].s + p.s)
```

## 2024 (flask 3.0)

Exit code: 0  |  1.02s  |  flask==3.0.3

### stdout
```
index: 200 'hello flask'
index content-type: text/html; charset=utf-8
user: 200 '{"name":"ada","upper":"ADA"}\n'
url_for user:  / user / ada%20lovelace
echo: 201 '{"received":{"items":["b","a"],"n":42}}\n'
redirect: 302 /
404: 404 '{"error":"not found","path":" / missing / page"}\n'
405: 405 GET, HEAD, OPTIONS
bad json: 201 '{"received":null}\n'
```

## 2026 (flask 3.1)

Exit code: 0  |  1.0s  |  flask==3.1.3

### stdout
```
index: 200 'hello flask'
index content-type: text/html; charset=utf-8
user: 200 '{"name":"ada","upper":"ADA"}\n'
url_for user:  / user / ada%20lovelace
echo: 201 '{"received":{"items":["b","a"],"n":42}}\n'
redirect: 302 /
404: 404 '{"error":"not found","path":" / missing / page"}\n'
405: 405 GET, HEAD, OPTIONS
bad json: 201 '{"received":null}\n'
```

## Diffs (consecutive eras)

--- stdout: 2021 (flask 2.0) → 2024 (flask 3.0) ---
--- 2021 (flask 2.0) stdout
+++ 2024 (flask 3.0) stdout
@@ -3,7 +3,7 @@
 user: 200 '{"name":"ada","upper":"ADA"}\n'
 url_for user:  / user / ada%20lovelace
 echo: 201 '{"received":{"items":["b","a"],"n":42}}\n'
-redirect: 302 http://localhost/
+redirect: 302 /
 404: 404 '{"error":"not found","path":" / missing / page"}\n'
 405: 405 GET, HEAD, OPTIONS
 bad json: 201 '{"received":null}\n'

--- stderr: 2021 (flask 2.0) → 2024 (flask 3.0) ---
--- 2021 (flask 2.0) stderr
+++ 2024 (flask 3.0) stderr
@@ -1,14 +0,0 @@
-<path>:810: DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
-  loader = pkgutil.get_loader(root_mod_name)
-<path>:1010: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
-  parts = parts or [ast.Str("")]
-<path>:1007: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
-  _convert(elem) if is_dynamic else ast.Str(s=elem)
-<path>:587: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
-  return Constant(*args, **kwargs)
-<path>:1014: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
-  if isinstance(p, ast.Str) and isinstance(ret[-1], ast.Str):
-<path>:1015: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
-  ret[-1] = ast.Str(ret[-1].s + p.s)
-<path>:1015: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
-  ret[-1] = ast.Str(ret[-1].s + p.s)

--- stdout: 2024 (flask 3.0) → 2026 (flask 3.1): identical ---

--- stderr: 2024 (flask 3.0) → 2026 (flask 3.1): identical ---

# dep-time-machine report

Snippet: `research/probes/flask_probe.py`  ·  Eras: `research/probes/eras_flask_multi.json`

# dep-time-machine results

## Summary

Era                  | Exit | Stdout  | Stderr   | Warnings | Time  | Installed                    
-------------------- | ---- | ------- | -------- | -------- | ----- | -----------------------------
v2_0_0 (flask 2.0.0) | 0    | 9 lines | 14 lines | 7        | 0.54s | flask==2.0.0, werkzeug==2.0.3
v2_0_2 (flask 2.0.2) | 0    | 9 lines | 14 lines | 7        | 1.34s | flask==2.0.2, werkzeug==2.0.3
v2_1_0 (flask 2.1.0) | 0    | 9 lines | 14 lines | 7        | 0.39s | flask==2.1.0, werkzeug==2.1.2
v2_2_2 (flask 2.2.2) | 0    | 9 lines | 14 lines | 7        | 0.63s | flask==2.2.2, werkzeug==2.2.3
v2_2_3 (flask 2.2.3) | 0    | 9 lines | 14 lines | 7        | 0.33s | flask==2.2.3, werkzeug==2.2.3
v2_3_3 (flask 2.3.3) | 0    | 9 lines | 0 lines  | 0        | 0.42s | flask==2.3.3, werkzeug==2.3.8
v3_0_1 (flask 3.0.1) | 0    | 9 lines | 0 lines  | 0        | 0.53s | flask==3.0.1, werkzeug==3.0.6
v3_0_3 (flask 3.0.3) | 0    | 9 lines | 0 lines  | 0        | 0.35s | flask==3.0.3, werkzeug==3.0.6
v3_1_0 (flask 3.1.0) | 0    | 9 lines | 0 lines  | 0        | 0.37s | flask==3.1.0, werkzeug==3.1.9
v3_1_1 (flask 3.1.1) | 0    | 9 lines | 0 lines  | 0        | 0.41s | flask==3.1.1, werkzeug==3.1.9
v3_1_2 (flask 3.1.2) | 0    | 9 lines | 0 lines  | 0        | 0.53s | flask==3.1.2, werkzeug==3.1.9
v3_1_3 (flask 3.1.3) | 0    | 9 lines | 0 lines  | 0        | 0.58s | flask==3.1.3, werkzeug==3.1.9

## Warnings

- v2_0_0 (flask 2.0.0): 7 warning(s) (DeprecationWarning x7)
  - DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
  - DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  - DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
- v2_0_2 (flask 2.0.2): 7 warning(s) (DeprecationWarning x7)
  - DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
  - DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  - DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
- v2_1_0 (flask 2.1.0): 7 warning(s) (DeprecationWarning x7)
  - DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
  - DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  - DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
- v2_2_2 (flask 2.2.2): 7 warning(s) (DeprecationWarning x7)
  - DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
  - DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  - DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
- v2_2_3 (flask 2.2.3): 7 warning(s) (DeprecationWarning x7)
  - DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
  - DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  - DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
- v2_3_3 (flask 2.3.3): no warnings
- v3_0_1 (flask 3.0.1): no warnings
- v3_0_3 (flask 3.0.3): no warnings
- v3_1_0 (flask 3.1.0): no warnings
- v3_1_1 (flask 3.1.1): no warnings
- v3_1_2 (flask 3.1.2): no warnings
- v3_1_3 (flask 3.1.3): no warnings
- Gone in v2_3_3 (flask 2.3.3): DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
- Gone in v2_3_3 (flask 2.3.3): DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
- Gone in v2_3_3 (flask 2.3.3): DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead

## v2_0_0 (flask 2.0.0)

Exit code: 0  |  0.54s  |  flask==2.0.0, werkzeug==2.0.3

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
/home/hatch/.cache/dep-time-machine/venvs/a98002adb62bcf45/lib/python3.12/site-packages/flask/scaffold.py:797: DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
  loader = pkgutil.get_loader(root_mod_name)
/home/hatch/.cache/dep-time-machine/venvs/a98002adb62bcf45/lib/python3.12/site-packages/werkzeug/routing.py:1010: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  parts = parts or [ast.Str("")]
/home/hatch/.cache/dep-time-machine/venvs/a98002adb62bcf45/lib/python3.12/site-packages/werkzeug/routing.py:1007: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  _convert(elem) if is_dynamic else ast.Str(s=elem)
/usr/lib/python3.12/ast.py:587: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
  return Constant(*args, **kwargs)
/home/hatch/.cache/dep-time-machine/venvs/a98002adb62bcf45/lib/python3.12/site-packages/werkzeug/routing.py:1014: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  if isinstance(p, ast.Str) and isinstance(ret[-1], ast.Str):
/home/hatch/.cache/dep-time-machine/venvs/a98002adb62bcf45/lib/python3.12/site-packages/werkzeug/routing.py:1015: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
  ret[-1] = ast.Str(ret[-1].s + p.s)
/home/hatch/.cache/dep-time-machine/venvs/a98002adb62bcf45/lib/python3.12/site-packages/werkzeug/routing.py:1015: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  ret[-1] = ast.Str(ret[-1].s + p.s)
```

## v2_0_2 (flask 2.0.2)

Exit code: 0  |  1.34s  |  flask==2.0.2, werkzeug==2.0.3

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
/home/hatch/.cache/dep-time-machine/venvs/08f2ca34217bf513/lib/python3.12/site-packages/flask/scaffold.py:810: DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
  loader = pkgutil.get_loader(root_mod_name)
/home/hatch/.cache/dep-time-machine/venvs/08f2ca34217bf513/lib/python3.12/site-packages/werkzeug/routing.py:1010: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  parts = parts or [ast.Str("")]
/home/hatch/.cache/dep-time-machine/venvs/08f2ca34217bf513/lib/python3.12/site-packages/werkzeug/routing.py:1007: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  _convert(elem) if is_dynamic else ast.Str(s=elem)
/usr/lib/python3.12/ast.py:587: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
  return Constant(*args, **kwargs)
/home/hatch/.cache/dep-time-machine/venvs/08f2ca34217bf513/lib/python3.12/site-packages/werkzeug/routing.py:1014: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  if isinstance(p, ast.Str) and isinstance(ret[-1], ast.Str):
/home/hatch/.cache/dep-time-machine/venvs/08f2ca34217bf513/lib/python3.12/site-packages/werkzeug/routing.py:1015: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
  ret[-1] = ast.Str(ret[-1].s + p.s)
/home/hatch/.cache/dep-time-machine/venvs/08f2ca34217bf513/lib/python3.12/site-packages/werkzeug/routing.py:1015: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  ret[-1] = ast.Str(ret[-1].s + p.s)
```

## v2_1_0 (flask 2.1.0)

Exit code: 0  |  0.39s  |  flask==2.1.0, werkzeug==2.1.2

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

### stderr
```
/home/hatch/.cache/dep-time-machine/venvs/3815cd8568fd4e70/lib/python3.12/site-packages/flask/scaffold.py:804: DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
  loader = pkgutil.get_loader(root_mod_name)
/home/hatch/.cache/dep-time-machine/venvs/3815cd8568fd4e70/lib/python3.12/site-packages/werkzeug/routing.py:1015: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  parts = parts or [ast.Str("")]
/home/hatch/.cache/dep-time-machine/venvs/3815cd8568fd4e70/lib/python3.12/site-packages/werkzeug/routing.py:1012: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  _convert(elem) if is_dynamic else ast.Str(s=elem)
/usr/lib/python3.12/ast.py:587: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
  return Constant(*args, **kwargs)
/home/hatch/.cache/dep-time-machine/venvs/3815cd8568fd4e70/lib/python3.12/site-packages/werkzeug/routing.py:1019: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  if isinstance(p, ast.Str) and isinstance(ret[-1], ast.Str):
/home/hatch/.cache/dep-time-machine/venvs/3815cd8568fd4e70/lib/python3.12/site-packages/werkzeug/routing.py:1020: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
  ret[-1] = ast.Str(ret[-1].s + p.s)
/home/hatch/.cache/dep-time-machine/venvs/3815cd8568fd4e70/lib/python3.12/site-packages/werkzeug/routing.py:1020: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  ret[-1] = ast.Str(ret[-1].s + p.s)
```

## v2_2_2 (flask 2.2.2)

Exit code: 0  |  0.63s  |  flask==2.2.2, werkzeug==2.2.3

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

### stderr
```
/home/hatch/.cache/dep-time-machine/venvs/572888b3131af1c8/lib/python3.12/site-packages/flask/scaffold.py:834: DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
  loader = pkgutil.get_loader(root_mod_name)
/home/hatch/.cache/dep-time-machine/venvs/572888b3131af1c8/lib/python3.12/site-packages/werkzeug/routing/rules.py:751: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  parts = parts or [ast.Str("")]
/home/hatch/.cache/dep-time-machine/venvs/572888b3131af1c8/lib/python3.12/site-packages/werkzeug/routing/rules.py:748: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  _convert(elem) if is_dynamic else ast.Str(s=elem)
/usr/lib/python3.12/ast.py:587: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
  return Constant(*args, **kwargs)
/home/hatch/.cache/dep-time-machine/venvs/572888b3131af1c8/lib/python3.12/site-packages/werkzeug/routing/rules.py:755: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  if isinstance(p, ast.Str) and isinstance(ret[-1], ast.Str):
/home/hatch/.cache/dep-time-machine/venvs/572888b3131af1c8/lib/python3.12/site-packages/werkzeug/routing/rules.py:756: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
  ret[-1] = ast.Str(ret[-1].s + p.s)
/home/hatch/.cache/dep-time-machine/venvs/572888b3131af1c8/lib/python3.12/site-packages/werkzeug/routing/rules.py:756: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  ret[-1] = ast.Str(ret[-1].s + p.s)
```

## v2_2_3 (flask 2.2.3)

Exit code: 0  |  0.33s  |  flask==2.2.3, werkzeug==2.2.3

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

### stderr
```
/home/hatch/.cache/dep-time-machine/venvs/4df078f7786653ee/lib/python3.12/site-packages/flask/scaffold.py:872: DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
  loader = pkgutil.get_loader(root_mod_name)
/home/hatch/.cache/dep-time-machine/venvs/4df078f7786653ee/lib/python3.12/site-packages/werkzeug/routing/rules.py:751: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  parts = parts or [ast.Str("")]
/home/hatch/.cache/dep-time-machine/venvs/4df078f7786653ee/lib/python3.12/site-packages/werkzeug/routing/rules.py:748: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  _convert(elem) if is_dynamic else ast.Str(s=elem)
/usr/lib/python3.12/ast.py:587: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
  return Constant(*args, **kwargs)
/home/hatch/.cache/dep-time-machine/venvs/4df078f7786653ee/lib/python3.12/site-packages/werkzeug/routing/rules.py:755: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  if isinstance(p, ast.Str) and isinstance(ret[-1], ast.Str):
/home/hatch/.cache/dep-time-machine/venvs/4df078f7786653ee/lib/python3.12/site-packages/werkzeug/routing/rules.py:756: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
  ret[-1] = ast.Str(ret[-1].s + p.s)
/home/hatch/.cache/dep-time-machine/venvs/4df078f7786653ee/lib/python3.12/site-packages/werkzeug/routing/rules.py:756: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  ret[-1] = ast.Str(ret[-1].s + p.s)
```

## v2_3_3 (flask 2.3.3)

Exit code: 0  |  0.42s  |  flask==2.3.3, werkzeug==2.3.8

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

## v3_0_1 (flask 3.0.1)

Exit code: 0  |  0.53s  |  flask==3.0.1, werkzeug==3.0.6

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

## v3_0_3 (flask 3.0.3)

Exit code: 0  |  0.35s  |  flask==3.0.3, werkzeug==3.0.6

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

## v3_1_0 (flask 3.1.0)

Exit code: 0  |  0.37s  |  flask==3.1.0, werkzeug==3.1.9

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

## v3_1_1 (flask 3.1.1)

Exit code: 0  |  0.41s  |  flask==3.1.1, werkzeug==3.1.9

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

## v3_1_2 (flask 3.1.2)

Exit code: 0  |  0.53s  |  flask==3.1.2, werkzeug==3.1.9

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

## v3_1_3 (flask 3.1.3)

Exit code: 0  |  0.58s  |  flask==3.1.3, werkzeug==3.1.9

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

--- stdout: v2_0_0 (flask 2.0.0) → v2_0_2 (flask 2.0.2): identical ---

--- stderr: v2_0_0 (flask 2.0.0) → v2_0_2 (flask 2.0.2) ---
--- v2_0_0 (flask 2.0.0) stderr
+++ v2_0_2 (flask 2.0.2) stderr
@@ -1,4 +1,4 @@
-<path>:797: DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
+<path>:810: DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
   loader = pkgutil.get_loader(root_mod_name)
 <path>:1010: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
   parts = parts or [ast.Str("")]

--- stdout: v2_0_2 (flask 2.0.2) → v2_1_0 (flask 2.1.0) ---
--- v2_0_2 (flask 2.0.2) stdout
+++ v2_1_0 (flask 2.1.0) stdout
@@ -3,7 +3,7 @@
 user: 200 '{"name":"ada","upper":"ADA"}\n'
 url_for user:  / user / ada%20lovelace
 echo: 201 '{"received":{"items":["b","a"],"n":42}}\n'
-redirect: 302 http://localhost/
+redirect: 302 /
 404: 404 '{"error":"not found","path":" / missing / page"}\n'
 405: 405 GET, HEAD, OPTIONS
 bad json: 201 '{"received":null}\n'

--- stderr: v2_0_2 (flask 2.0.2) → v2_1_0 (flask 2.1.0) ---
--- v2_0_2 (flask 2.0.2) stderr
+++ v2_1_0 (flask 2.1.0) stderr
@@ -1,14 +1,14 @@
-<path>:810: DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
+<path>:804: DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
   loader = pkgutil.get_loader(root_mod_name)
-<path>:1010: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
+<path>:1015: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
   parts = parts or [ast.Str("")]
-<path>:1007: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
+<path>:1012: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
   _convert(elem) if is_dynamic else ast.Str(s=elem)
 <path>:587: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
   return Constant(*args, **kwargs)
-<path>:1014: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
+<path>:1019: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
   if isinstance(p, ast.Str) and isinstance(ret[-1], ast.Str):
-<path>:1015: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
+<path>:1020: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
   ret[-1] = ast.Str(ret[-1].s + p.s)
-<path>:1015: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
+<path>:1020: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
   ret[-1] = ast.Str(ret[-1].s + p.s)

--- stdout: v2_1_0 (flask 2.1.0) → v2_2_2 (flask 2.2.2): identical ---

--- stderr: v2_1_0 (flask 2.1.0) → v2_2_2 (flask 2.2.2) ---
--- v2_1_0 (flask 2.1.0) stderr
+++ v2_2_2 (flask 2.2.2) stderr
@@ -1,14 +1,14 @@
-<path>:804: DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
+<path>:834: DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
   loader = pkgutil.get_loader(root_mod_name)
-<path>:1015: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
+<path>:751: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
   parts = parts or [ast.Str("")]
-<path>:1012: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
+<path>:748: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
   _convert(elem) if is_dynamic else ast.Str(s=elem)
 <path>:587: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
   return Constant(*args, **kwargs)
-<path>:1019: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
+<path>:755: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
   if isinstance(p, ast.Str) and isinstance(ret[-1], ast.Str):
-<path>:1020: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
+<path>:756: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
   ret[-1] = ast.Str(ret[-1].s + p.s)
-<path>:1020: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
+<path>:756: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
   ret[-1] = ast.Str(ret[-1].s + p.s)

--- stdout: v2_2_2 (flask 2.2.2) → v2_2_3 (flask 2.2.3): identical ---

--- stderr: v2_2_2 (flask 2.2.2) → v2_2_3 (flask 2.2.3) ---
--- v2_2_2 (flask 2.2.2) stderr
+++ v2_2_3 (flask 2.2.3) stderr
@@ -1,4 +1,4 @@
-<path>:834: DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
+<path>:872: DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
   loader = pkgutil.get_loader(root_mod_name)
 <path>:751: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
   parts = parts or [ast.Str("")]

--- stdout: v2_2_3 (flask 2.2.3) → v2_3_3 (flask 2.3.3): identical ---

--- stderr: v2_2_3 (flask 2.2.3) → v2_3_3 (flask 2.3.3) ---
--- v2_2_3 (flask 2.2.3) stderr
+++ v2_3_3 (flask 2.3.3) stderr
@@ -1,14 +0,0 @@
-<path>:872: DeprecationWarning: 'pkgutil.get_loader' is deprecated and slated for removal in Python 3.14; use importlib.util.find_spec() instead
-  loader = pkgutil.get_loader(root_mod_name)
-<path>:751: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
-  parts = parts or [ast.Str("")]
-<path>:748: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
-  _convert(elem) if is_dynamic else ast.Str(s=elem)
-<path>:587: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
-  return Constant(*args, **kwargs)
-<path>:755: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
-  if isinstance(p, ast.Str) and isinstance(ret[-1], ast.Str):
-<path>:756: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
-  ret[-1] = ast.Str(ret[-1].s + p.s)
-<path>:756: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
-  ret[-1] = ast.Str(ret[-1].s + p.s)

--- stdout: v2_3_3 (flask 2.3.3) → v3_0_1 (flask 3.0.1): identical ---

--- stderr: v2_3_3 (flask 2.3.3) → v3_0_1 (flask 3.0.1): identical ---

--- stdout: v3_0_1 (flask 3.0.1) → v3_0_3 (flask 3.0.3): identical ---

--- stderr: v3_0_1 (flask 3.0.1) → v3_0_3 (flask 3.0.3): identical ---

--- stdout: v3_0_3 (flask 3.0.3) → v3_1_0 (flask 3.1.0): identical ---

--- stderr: v3_0_3 (flask 3.0.3) → v3_1_0 (flask 3.1.0): identical ---

--- stdout: v3_1_0 (flask 3.1.0) → v3_1_1 (flask 3.1.1): identical ---

--- stderr: v3_1_0 (flask 3.1.0) → v3_1_1 (flask 3.1.1): identical ---

--- stdout: v3_1_1 (flask 3.1.1) → v3_1_2 (flask 3.1.2): identical ---

--- stderr: v3_1_1 (flask 3.1.1) → v3_1_2 (flask 3.1.2): identical ---

--- stdout: v3_1_2 (flask 3.1.2) → v3_1_3 (flask 3.1.3): identical ---

--- stderr: v3_1_2 (flask 3.1.2) → v3_1_3 (flask 3.1.3): identical ---

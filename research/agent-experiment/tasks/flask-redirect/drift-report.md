# dep-time-machine report

Snippet: `research/agent-experiment/tasks/flask-redirect//check.py`  ·  Eras: `research/agent-experiment/tasks/flask-redirect//eras.json`

# dep-time-machine results

## Summary

Era | Exit | Stdout  | Stderr   | Warnings | Time  | Installed                    
--- | ---- | ------- | -------- | -------- | ----- | -----------------------------
old | 0    | 1 lines | 12 lines | 6        | 0.41s | flask==2.0.2, werkzeug==2.0.3
new | 1    | 0 lines | 5 lines  | 0        | 0.48s | flask==3.0.3                 

## Warnings

- old: 6 warning(s) (DeprecationWarning x6)
  - DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead
  - DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
- new: no warnings
- Gone in new: DeprecationWarning: Attribute s is deprecated and will be removed in Python 3.14; use value instead
- Gone in new: DeprecationWarning: ast.Str is deprecated and will be removed in Python 3.14; use ast.Constant instead

## old

Exit code: 0  |  0.41s  |  flask==2.0.2, werkzeug==2.0.3

### stdout
```
PASS
```

### stderr
```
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

## new

Exit code: 1  |  0.48s  |  flask==3.0.3

### stdout
```

```

### stderr
```
Traceback (most recent call last):
  File "/home/hatch/workspace/proactivity/dep-time-machine/research/agent-experiment/tasks/flask-redirect/check.py", line 5, in <module>
    assert loc == "http://localhost/new", loc
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: /new
```

## Diffs (consecutive eras)

--- stdout: old → new ---
--- old stdout
+++ new stdout
@@ -1 +0,0 @@
-PASS

--- stderr: old → new ---
--- old stderr
+++ new stderr
@@ -1,12 +1,5 @@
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
+Traceback (most recent call last):
+  File "<path>/check.py", line 5, in <module>
+    assert loc == "http://localhost/new", loc
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+AssertionError: <path>

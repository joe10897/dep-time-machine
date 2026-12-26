# dep-time-machine report

Snippet: `research/probes/django_probe.py`  ·  Eras: `research/probes/eras_django.json`

# dep-time-machine results

## Summary

Era               | Exit | Stdout   | Stderr  | Warnings | Time  | Installed    
----------------- | ---- | -------- | ------- | -------- | ----- | -------------
2021 (django 4.0) | 0    | 15 lines | 4 lines | 2        | 0.42s | django==4.0  
2024 (django 5.1) | 0    | 15 lines | 0 lines | 0        | 0.93s | django==5.1.4
2026 (django 6.1) | 0    | 15 lines | 0 lines | 0        | 0.51s | django==6.1.4

## Warnings

- 2021 (django 4.0): 2 warning(s) (DeprecationWarning x2)
  - DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13
  - DeprecationWarning: 'locale.getdefaultlocale' is deprecated and slated for removal in Python 3.15. Use setlocale(), getencoding() and getlocale() instead.
- 2024 (django 5.1): no warnings
- 2026 (django 6.1): no warnings
- Gone in 2024 (django 5.1): DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13
- Gone in 2024 (django 5.1): DeprecationWarning: 'locale.getdefaultlocale' is deprecated and slated for removal in Python 3.15. Use setlocale(), getencoding() and getlocale() instead.

## 2021 (django 4.0)

Exit code: 0  |  0.42s  |  django==4.0

### stdout
```
reverse: /items/42/
resolve: item {'item_id': 7}
resolver404: {'tried': [[<URLPattern 'items/<int:item_id>/' [name='item']
form valid: False
form errors: [('age', ['Ensure this value is less than or equal to 150.']), ('code', ['Ensure this value has at least 3 characters (it has 1).']), ('email', ['Enter a valid email address.'])]
url validator error: ['Enter a valid URL.']
email validator error: ['Enter a valid email address.']
template: &lt;Ada&gt;|none|3.14|a, b
querydict: [('a', ['1', '2']), ('b', ['hello world']), ('c', ['中文']), ('d', [''])]
jsonresponse: 200 application/json {"b": 1, "a": [1, 2]}
slugify: hello-world-2026
truncate: one two three…
timesince: 3 weeks
dateformat: 2026-01-15 12:00
parse_datetime: 2026-01-15T12:00:00+00:00
```

### stderr
```
/home/hatch/.cache/dep-time-machine/venvs/74e31f381c84137b/lib/python3.12/site-packages/django/http/request.py:1: DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13
  import cgi
/home/hatch/.cache/dep-time-machine/venvs/74e31f381c84137b/lib/python3.12/site-packages/django/utils/encoding.py:248: DeprecationWarning: 'locale.getdefaultlocale' is deprecated and slated for removal in Python 3.15. Use setlocale(), getencoding() and getlocale() instead.
  encoding = locale.getdefaultlocale()[1] or 'ascii'
```

## 2024 (django 5.1)

Exit code: 0  |  0.93s  |  django==5.1.4

### stdout
```
reverse: /items/42/
resolve: item {'item_id': 7}
resolver404: {'tried': [[<URLPattern 'items/<int:item_id>/' [name='item']
form valid: False
form errors: [('age', ['Ensure this value is less than or equal to 150.']), ('code', ['Ensure this value has at least 3 characters (it has 1).']), ('email', ['Enter a valid email address.'])]
url validator error: ['Enter a valid URL.']
email validator error: ['Enter a valid email address.']
template: &lt;Ada&gt;|none|3.14|a, b
querydict: [('a', ['1', '2']), ('b', ['hello world']), ('c', ['中文']), ('d', [''])]
jsonresponse: 200 application/json {"b": 1, "a": [1, 2]}
slugify: hello-world-2026
truncate: one two three…
timesince: 3 weeks
dateformat: 2026-01-15 12:00
parse_datetime: 2026-01-15T12:00:00+00:00
```

## 2026 (django 6.1)

Exit code: 0  |  0.51s  |  django==6.1.4

### stdout
```
reverse: /items/42/
resolve: item {'item_id': 7}
resolver404: {'tried': [[<URLPattern 'items/<int:item_id>/' [name='item']
form valid: False
form errors: [('age', ['Ensure this value is less than or equal to 150.']), ('code', ['Ensure this value has at least 3 characters (it has 1).']), ('email', ['Enter a valid email address.'])]
url validator error: ['Enter a valid URL.']
email validator error: ['Enter a valid email address.']
template: &lt;Ada&gt;|none|3.14|a, b
querydict: [('a', ['1', '2']), ('b', ['hello world']), ('c', ['中文']), ('d', [''])]
jsonresponse: 200 application/json {"b": 1, "a": [1, 2]}
slugify: hello-world-2026
truncate: one two three…
timesince: 3 weeks
dateformat: 2026-01-15 12:00
parse_datetime: 2026-01-15T12:00:00+00:00
```

## Diffs (consecutive eras)

--- stdout: 2021 (django 4.0) → 2024 (django 5.1): identical ---

--- stderr: 2021 (django 4.0) → 2024 (django 5.1) ---
--- 2021 (django 4.0) stderr
+++ 2024 (django 5.1) stderr
@@ -1,4 +0,0 @@
-<path>:1: DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13
-  import cgi
-<path>:248: DeprecationWarning: 'locale.getdefaultlocale' is deprecated and slated for removal in Python 3.15. Use setlocale(), getencoding() and getlocale() instead.
-  encoding = locale.getdefaultlocale()[1] or 'ascii'

--- stdout: 2024 (django 5.1) → 2026 (django 6.1): identical ---

--- stderr: 2024 (django 5.1) → 2026 (django 6.1): identical ---

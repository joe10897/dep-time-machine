# dep-time-machine report

Snippet: `research/probes/jinja2_probe.py`  ·  Eras: `research/probes/eras_jinja2.json`

# dep-time-machine results

## Summary

Era                                             | Exit | Stdout   | Stderr  | Warnings | Time  | Installed                       
----------------------------------------------- | ---- | -------- | ------- | -------- | ----- | --------------------------------
2021 (jinja2 3.0.3 (+markupsafe 2.0.1 era pin)) | 0    | 15 lines | 0 lines | 0        | 0.12s | jinja2==3.0.3, markupsafe==2.0.1
2024 (jinja2 3.1.5)                             | 0    | 15 lines | 0 lines | 0        | 0.11s | jinja2==3.1.5                   
2026 (jinja2 3.1.6 (latest; no 2026 release))   | 0    | 15 lines | 0 lines | 0        | 0.11s | jinja2==3.1.6                   

## Warnings

No warnings captured in stderr.

## 2021 (jinja2 3.0.3 (+markupsafe 2.0.1 era pin))

Exit code: 0  |  0.12s  |  jinja2==3.0.3, markupsafe==2.0.1

### stdout
```
render: 'Hello ADA!'
sort filter: '[1, 2, 3]'
dictsort: "[('a', 2), ('B', 1)]"
tojson: '{"a": "\\u003cx\\u003e", "b": 1}'
urlencode: 'a%20b%26c'
filesizeformat: '1.2 MB'
undefined default: '[]'
undefined attr: UndefinedError 'missing' is undefined
undefined strict: UndefinedError 'missing' is undefined
autoescape: '&lt;b&gt;&amp;'
safe filter: '<b>'
syntax error: TemplateSyntaxError Expected an expression, got 'end of statement block'
loop: '1:10:False;2:20:True;'
whitespace: "'abc'"
math: '3 1 1024'
```

## 2024 (jinja2 3.1.5)

Exit code: 0  |  0.11s  |  jinja2==3.1.5

### stdout
```
render: 'Hello ADA!'
sort filter: '[1, 2, 3]'
dictsort: "[('a', 2), ('B', 1)]"
tojson: '{"a": "\\u003cx\\u003e", "b": 1}'
urlencode: 'a%20b%26c'
filesizeformat: '1.2 MB'
undefined default: '[]'
undefined attr: UndefinedError 'missing' is undefined
undefined strict: UndefinedError 'missing' is undefined
autoescape: '&lt;b&gt;&amp;'
safe filter: '<b>'
syntax error: TemplateSyntaxError Expected an expression, got 'end of statement block'
loop: '1:10:False;2:20:True;'
whitespace: "'abc'"
math: '3 1 1024'
```

## 2026 (jinja2 3.1.6 (latest; no 2026 release))

Exit code: 0  |  0.11s  |  jinja2==3.1.6

### stdout
```
render: 'Hello ADA!'
sort filter: '[1, 2, 3]'
dictsort: "[('a', 2), ('B', 1)]"
tojson: '{"a": "\\u003cx\\u003e", "b": 1}'
urlencode: 'a%20b%26c'
filesizeformat: '1.2 MB'
undefined default: '[]'
undefined attr: UndefinedError 'missing' is undefined
undefined strict: UndefinedError 'missing' is undefined
autoescape: '&lt;b&gt;&amp;'
safe filter: '<b>'
syntax error: TemplateSyntaxError Expected an expression, got 'end of statement block'
loop: '1:10:False;2:20:True;'
whitespace: "'abc'"
math: '3 1 1024'
```

## Diffs (consecutive eras)

--- stdout: 2021 (jinja2 3.0.3 (+markupsafe 2.0.1 era pin)) → 2024 (jinja2 3.1.5): identical ---

--- stderr: 2021 (jinja2 3.0.3 (+markupsafe 2.0.1 era pin)) → 2024 (jinja2 3.1.5): identical ---

--- stdout: 2024 (jinja2 3.1.5) → 2026 (jinja2 3.1.6 (latest; no 2026 release)): identical ---

--- stderr: 2024 (jinja2 3.1.5) → 2026 (jinja2 3.1.6 (latest; no 2026 release)): identical ---

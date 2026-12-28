# dep-time-machine report

Snippet: `research/probes/orjson_probe.py`  ·  Eras: `research/probes/eras_orjson.json`

# dep-time-machine results

## Summary

Era                                                                    | Exit | Stdout   | Stderr  | Warnings | Time  | Installed      
---------------------------------------------------------------------- | ---- | -------- | ------- | -------- | ----- | ---------------
2021 (orjson 3.9.3 (earliest cp312; 2021 3.6.5 uninstallable on 3.12)) | 0    | 18 lines | 0 lines | 0        | 0.07s | orjson==3.9.3  
2024 (orjson 3.10.13)                                                  | 0    | 18 lines | 0 lines | 0        | 0.08s | orjson==3.10.13
2026 (orjson 3.13.0)                                                   | 0    | 18 lines | 0 lines | 0        | 0.05s | orjson==3.13.0 

## Warnings

No warnings captured in stderr.

## 2021 (orjson 3.9.3 (earliest cp312; 2021 3.6.5 uninstallable on 3.12))

Exit code: 0  |  0.07s  |  orjson==3.9.3

### stdout
```
dumps: b'{"b":1,"a":[1,2.5,"x",true,null]}'
dumps sorted: b'{"a":2,"b":1}'
datetime: b'"2021-01-02T03:04:05+00:00"'
datetime naive: b'"2021-01-02T03:04:05"'
date: b'"2021-01-02"'
uuid: b'"00000000-0000-0000-0000-00000000002a"'
dataclass: b'{"a":1,"b":"x"}'
int keys: TypeError Dict key must be str
int keys opt: b'{"1":"a"}'
tuple: b'[1,2]'
nan: b'null'
huge int: TypeError Integer exceeds 64-bit range
decimal: TypeError Type is not JSON serializable: decimal.Decimal
surrogate: TypeError str is not valid UTF-8: surrogates not allowed
loads: {'a': [1, 2.5]}
loads bad: JSONDecodeError unexpected character: line 1 column 2 (char 1)
loads trailing: JSONDecodeError unexpected content after document: line 1 column 4 (char 3)
indent: b'{\n  "a": 1\n}'
```

## 2024 (orjson 3.10.13)

Exit code: 0  |  0.08s  |  orjson==3.10.13

### stdout
```
dumps: b'{"b":1,"a":[1,2.5,"x",true,null]}'
dumps sorted: b'{"a":2,"b":1}'
datetime: b'"2021-01-02T03:04:05+00:00"'
datetime naive: b'"2021-01-02T03:04:05"'
date: b'"2021-01-02"'
uuid: b'"00000000-0000-0000-0000-00000000002a"'
dataclass: b'{"a":1,"b":"x"}'
int keys: TypeError Dict key must be str
int keys opt: b'{"1":"a"}'
tuple: b'[1,2]'
nan: b'null'
huge int: TypeError Integer exceeds 64-bit range
decimal: TypeError Type is not JSON serializable: decimal.Decimal
surrogate: TypeError str is not valid UTF-8: surrogates not allowed
loads: {'a': [1, 2.5]}
loads bad: JSONDecodeError unexpected character: line 1 column 2 (char 1)
loads trailing: JSONDecodeError unexpected content after document: line 1 column 4 (char 3)
indent: b'{\n  "a": 1\n}'
```

## 2026 (orjson 3.13.0)

Exit code: 0  |  0.05s  |  orjson==3.13.0

### stdout
```
dumps: b'{"b":1,"a":[1,2.5,"x",true,null]}'
dumps sorted: b'{"a":2,"b":1}'
datetime: b'"2021-01-02T03:04:05+00:00"'
datetime naive: b'"2021-01-02T03:04:05"'
date: b'"2021-01-02"'
uuid: b'"00000000-0000-0000-0000-00000000002a"'
dataclass: b'{"a":1,"b":"x"}'
int keys: TypeError Dict key must be str
int keys opt: b'{"1":"a"}'
tuple: b'[1,2]'
nan: b'null'
huge int: TypeError Integer exceeds 64-bit range
decimal: TypeError Type is not JSON serializable: decimal.Decimal
surrogate: TypeError str is not valid UTF-8: surrogates not allowed
loads: {'a': [1, 2.5]}
loads bad: JSONDecodeError unexpected character, expected a string key: line 1 column 2 (char 1)
loads trailing: JSONDecodeError unexpected content after document: line 1 column 4 (char 3)
indent: b'{\n  "a": 1\n}'
```

## Diffs (consecutive eras)

--- stdout: 2021 (orjson 3.9.3 (earliest cp312; 2021 3.6.5 uninstallable on 3.12)) → 2024 (orjson 3.10.13): identical ---

--- stderr: 2021 (orjson 3.9.3 (earliest cp312; 2021 3.6.5 uninstallable on 3.12)) → 2024 (orjson 3.10.13): identical ---

--- stdout: 2024 (orjson 3.10.13) → 2026 (orjson 3.13.0) ---
--- 2024 (orjson 3.10.13) stdout
+++ 2026 (orjson 3.13.0) stdout
@@ -13,6 +13,6 @@
 decimal: TypeError Type is not JSON serializable: decimal.Decimal
 surrogate: TypeError str is not valid UTF-8: surrogates not allowed
 loads: {'a': [1, 2.5]}
-loads bad: JSONDecodeError unexpected character: line 1 column 2 (char 1)
+loads bad: JSONDecodeError unexpected character, expected a string key: line 1 column 2 (char 1)
 loads trailing: JSONDecodeError unexpected content after document: line 1 column 4 (char 3)
 indent: b'{\n  "a": 1\n}'

--- stderr: 2024 (orjson 3.10.13) → 2026 (orjson 3.13.0): identical ---

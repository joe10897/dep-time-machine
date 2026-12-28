# dep-time-machine report

Snippet: `research/probes/marshmallow_probe.py`  ·  Eras: `research/probes/eras_marshmallow.json`

# dep-time-machine results

## Summary

Era                                                                                           | Exit | Stdout   | Stderr  | Warnings | Time  | Installed          
--------------------------------------------------------------------------------------------- | ---- | -------- | ------- | -------- | ----- | -------------------
2021 (marshmallow 3.15.0 (earliest runnable on 3.12; 2021 3.14.1 crashes: distutils removed)) | 0    | 14 lines | 0 lines | 0        | 0.1s  | marshmallow==3.15.0
2024 (marshmallow 3.23.2)                                                                     | 0    | 14 lines | 0 lines | 0        | 0.17s | marshmallow==3.23.2
2026 (marshmallow 4.4.0)                                                                      | 0    | 14 lines | 0 lines | 0        | 0.21s | marshmallow==4.4.0 

## Warnings

No warnings captured in stderr.

## 2021 (marshmallow 3.15.0 (earliest runnable on 3.12; 2021 3.14.1 crashes: distutils removed))

Exit code: 0  |  0.1s  |  marshmallow==3.15.0

### stdout
```
load ok: {'active': True, 'age': 36, 'name': 'Ada', 'tags': ['x']}
load missing: ValidationError {'name': ['Missing data for required field.']}
load bad age: ValidationError {'age': ['Not a valid integer.']}
load bad email: ValidationError {'email': ['Not a valid email address.']}
load bad url: ValidationError {'homepage': ['Not a valid URL.']}
load relative url: ValidationError {'homepage': ['Not a valid URL.']}
unknown default: ValidationError {'zzz': ['Unknown field.']}
unknown raise: ValidationError {'zzz': ['Unknown field.']}
bool yes: {'active': True, 'age': 0, 'name': 'Ada'}
bool 1: {'active': True, 'age': 0, 'name': 'Ada'}
bool maybe: ValidationError {'active': ['Not a valid boolean.']}
dump: {'active': False, 'age': 36, 'name': 'Ada'}
nested error: ValidationError {'user': {'age': ['Not a valid integer.'], 'name': ['Missing data for required field.']}}
partial: {}
```

## 2024 (marshmallow 3.23.2)

Exit code: 0  |  0.17s  |  marshmallow==3.23.2

### stdout
```
load ok: {'active': True, 'age': 36, 'name': 'Ada', 'tags': ['x']}
load missing: ValidationError {'name': ['Missing data for required field.']}
load bad age: ValidationError {'age': ['Not a valid integer.']}
load bad email: ValidationError {'email': ['Not a valid email address.']}
load bad url: ValidationError {'homepage': ['Not a valid URL.']}
load relative url: ValidationError {'homepage': ['Not a valid URL.']}
unknown default: ValidationError {'zzz': ['Unknown field.']}
unknown raise: ValidationError {'zzz': ['Unknown field.']}
bool yes: {'active': True, 'age': 0, 'name': 'Ada'}
bool 1: {'active': True, 'age': 0, 'name': 'Ada'}
bool maybe: ValidationError {'active': ['Not a valid boolean.']}
dump: {'active': False, 'age': 36, 'name': 'Ada'}
nested error: ValidationError {'user': {'age': ['Not a valid integer.'], 'name': ['Missing data for required field.']}}
partial: {}
```

## 2026 (marshmallow 4.4.0)

Exit code: 0  |  0.21s  |  marshmallow==4.4.0

### stdout
```
load ok: {'active': True, 'age': 36, 'name': 'Ada', 'tags': ['x']}
load missing: ValidationError {'name': ['Missing data for required field.']}
load bad age: ValidationError {'age': ['Not a valid integer.']}
load bad email: ValidationError {'email': ['Not a valid email address.']}
load bad url: ValidationError {'homepage': ['Not a valid URL.']}
load relative url: ValidationError {'homepage': ['Not a valid URL.']}
unknown default: ValidationError {'zzz': ['Unknown field.']}
unknown raise: ValidationError {'zzz': ['Unknown field.']}
bool yes: {'active': True, 'age': 0, 'name': 'Ada'}
bool 1: {'active': True, 'age': 0, 'name': 'Ada'}
bool maybe: ValidationError {'active': ['Not a valid boolean.']}
dump: {'active': False, 'age': 36, 'name': 'Ada'}
nested error: ValidationError {'user': {'age': ['Not a valid integer.'], 'name': ['Missing data for required field.']}}
partial: {}
```

## Diffs (consecutive eras)

--- stdout: 2021 (marshmallow 3.15.0 (earliest runnable on 3.12; 2021 3.14.1 crashes: distutils removed)) → 2024 (marshmallow 3.23.2): identical ---

--- stderr: 2021 (marshmallow 3.15.0 (earliest runnable on 3.12; 2021 3.14.1 crashes: distutils removed)) → 2024 (marshmallow 3.23.2): identical ---

--- stdout: 2024 (marshmallow 3.23.2) → 2026 (marshmallow 4.4.0): identical ---

--- stderr: 2024 (marshmallow 3.23.2) → 2026 (marshmallow 4.4.0): identical ---

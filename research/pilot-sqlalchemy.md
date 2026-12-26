# dep-time-machine report

Snippet: `research/probes/sqlalchemy_probe.py`  ·  Eras: `research/probes/eras_sqlalchemy.json`

# dep-time-machine results

## Summary

Era                   | Exit | Stdout  | Stderr  | Warnings | Time  | Installed         
--------------------- | ---- | ------- | ------- | -------- | ----- | ------------------
2021 (sqlalchemy 1.4) | 0    | 8 lines | 2 lines | 1        | 0.76s | sqlalchemy==1.4.29
2024 (sqlalchemy 2.0) | 0    | 8 lines | 0 lines | 0        | 0.45s | sqlalchemy==2.0.36
2026 (sqlalchemy 2.1) | 0    | 8 lines | 0 lines | 0        | 0.57s | sqlalchemy==2.1.10

## Warnings

- 2021 (sqlalchemy 1.4): 1 warning(s) (DeprecationWarning x1)
  - DeprecationWarning: datetime.datetime.utcfromtimestamp() is deprecated and scheduled for removal in a future version. Use timezone-aware objects to represent...
- 2024 (sqlalchemy 2.0): no warnings
- 2026 (sqlalchemy 2.1): no warnings
- Gone in 2024 (sqlalchemy 2.0): DeprecationWarning: datetime.datetime.utcfromtimestamp() is deprecated and scheduled for removal in a future version. Use timezone-aware objects to represent da

## 2021 (sqlalchemy 1.4)

Exit code: 0  |  0.76s  |  sqlalchemy==1.4.29

### stdout
```
rows: [(1, 'ada'), (2, 'grace')]
compiled: SELECT users.name 
FROM users 
WHERE users.id > 1
count: 2
dup raises: IntegrityError UNIQUE constraint failed: users.name
missing table raises: OperationalError no such table: nope
reflected cols: ['id', 'name']
```

### stderr
```
/home/hatch/.cache/dep-time-machine/venvs/d42b91650cc31c7b/lib/python3.12/site-packages/sqlalchemy/sql/sqltypes.py:2045: DeprecationWarning: datetime.datetime.utcfromtimestamp() is deprecated and scheduled for removal in a future version. Use timezone-aware objects to represent datetimes in UTC: datetime.datetime.fromtimestamp(timestamp, datetime.UTC).
  epoch = dt.datetime.utcfromtimestamp(0)
```

## 2024 (sqlalchemy 2.0)

Exit code: 0  |  0.45s  |  sqlalchemy==2.0.36

### stdout
```
rows: [(1, 'ada'), (2, 'grace')]
compiled: SELECT users.name 
FROM users 
WHERE users.id > 1
count: 2
dup raises: IntegrityError UNIQUE constraint failed: users.name
missing table raises: OperationalError no such table: nope
reflected cols: ['id', 'name']
```

## 2026 (sqlalchemy 2.1)

Exit code: 0  |  0.57s  |  sqlalchemy==2.1.10

### stdout
```
rows: [(1, 'ada'), (2, 'grace')]
compiled: SELECT users.name 
FROM users 
WHERE users.id > 1
count: 2
dup raises: IntegrityError UNIQUE constraint failed: users.name
missing table raises: OperationalError no such table: nope
reflected cols: ['id', 'name']
```

## Diffs (consecutive eras)

--- stdout: 2021 (sqlalchemy 1.4) → 2024 (sqlalchemy 2.0): identical ---

--- stderr: 2021 (sqlalchemy 1.4) → 2024 (sqlalchemy 2.0) ---
--- 2021 (sqlalchemy 1.4) stderr
+++ 2024 (sqlalchemy 2.0) stderr
@@ -1,2 +0,0 @@
-<path>:2045: DeprecationWarning: datetime.datetime.utcfromtimestamp() is deprecated and scheduled for removal in a future version. Use timezone-aware objects to represent datetimes in UTC: datetime.datetime.fromtimestamp(timestamp, datetime.UTC).
-  epoch = dt.datetime.utcfromtimestamp(0)

--- stdout: 2024 (sqlalchemy 2.0) → 2026 (sqlalchemy 2.1): identical ---

--- stderr: 2024 (sqlalchemy 2.0) → 2026 (sqlalchemy 2.1): identical ---

# dep-time-machine report

Snippet: `research/probes/psycopg_probe.py`  ·  Eras: `research/probes/eras_psycopg.json`

# dep-time-machine results

## Summary

Era                                                                                    | Exit | Stdout   | Stderr  | Warnings | Time  | Installed      
-------------------------------------------------------------------------------------- | ---- | -------- | ------- | -------- | ----- | ---------------
2021 (psycopg 3.1.12 (earliest cp312 binary; 2021 3.0.7 binary uninstallable on 3.12)) | 0    | 22 lines | 0 lines | 0        | 0.43s | psycopg==3.1.12
2024 (psycopg 3.2.3)                                                                   | 0    | 22 lines | 0 lines | 0        | 0.47s | psycopg==3.2.3 
2026 (psycopg 3.3.11)                                                                  | 0    | 22 lines | 0 lines | 0        | 0.23s | psycopg==3.3.11

## Warnings

No warnings captured in stderr.

## 2021 (psycopg 3.1.12 (earliest cp312 binary; 2021 3.0.7 binary uninstallable on 3.12))

Exit code: 0  |  0.43s  |  psycopg==3.1.12

### stdout
```
dump int: bytearray(b'42')
dump str: bytearray(b"o\'clock")
dump bool: bytearray(b't')
dump none: NotImplementedError NULL is passed to Postgres in other ways
dump list: b'{1,2,3}'
dump str list: b'{a,b}'
dump dict: ProgrammingError cannot adapt type 'dict' using placeholder '%t' (format: TEXT)
dump decimal: bytearray(b'1.50')
dump bytes: bytearray(b'\\\\000\\\\377')
dump date: bytearray(b'2021-01-02')
dump datetime: bytearray(b'2021-01-02 03:04:05+00:00')
dump uuid: b'0000000000000000000000000000002a'
identifier: ValueError a connection is necessary for Identifier
literal: "'o''clock'"
placeholder: '%(name)s'
conninfo parse: {'dbname': 'app', 'host': 'example.com', 'port': '5433', 'user': 'ada'}
conninfo make: "host=example.com dbname=app password='p w'"
conninfo bad: ProgrammingError missing "=" after "host" in connection info string

unique violation sqlstate: '23505'
undefined table sqlstate: '42P01'
dump object: ProgrammingError cannot adapt type 'object' using placeholder '%t' (format: TEXT)
```

## 2024 (psycopg 3.2.3)

Exit code: 0  |  0.47s  |  psycopg==3.2.3

### stdout
```
dump int: bytearray(b'42')
dump str: bytearray(b"o\'clock")
dump bool: bytearray(b't')
dump none: NotImplementedError NULL is passed to Postgres in other ways
dump list: b'{1,2,3}'
dump str list: b'{a,b}'
dump dict: ProgrammingError cannot adapt type 'dict' using placeholder '%t' (format: TEXT)
dump decimal: bytearray(b'1.50')
dump bytes: bytearray(b'\\\\000\\\\377')
dump date: bytearray(b'2021-01-02')
dump datetime: bytearray(b'2021-01-02 03:04:05+00:00')
dump uuid: b'0000000000000000000000000000002a'
identifier: '"weird""name"'
literal: "'o''clock'"
placeholder: '%(name)s'
conninfo parse: {'dbname': 'app', 'host': 'example.com', 'port': '5433', 'user': 'ada'}
conninfo make: "host=example.com dbname=app password='p w'"
conninfo bad: ProgrammingError missing "=" after "host" in connection info string

unique violation sqlstate: '23505'
undefined table sqlstate: '42P01'
dump object: ProgrammingError cannot adapt type 'object' using placeholder '%t' (format: TEXT)
```

## 2026 (psycopg 3.3.11)

Exit code: 0  |  0.23s  |  psycopg==3.3.11

### stdout
```
dump int: bytearray(b'42')
dump str: bytearray(b"o\'clock")
dump bool: bytearray(b't')
dump none: NotImplementedError NULL is passed to Postgres in other ways
dump list: b'{1,2,3}'
dump str list: b'{a,b}'
dump dict: ProgrammingError cannot adapt type 'dict' using placeholder '%t' (format: TEXT)
dump decimal: bytearray(b'1.50')
dump bytes: bytearray(b'\\\\000\\\\377')
dump date: bytearray(b'2021-01-02')
dump datetime: bytearray(b'2021-01-02 03:04:05+00:00')
dump uuid: b'0000000000000000000000000000002a'
identifier: '"weird""name"'
literal: "'o''clock'"
placeholder: '%(name)s'
conninfo parse: {'dbname': 'app', 'host': 'example.com', 'port': '5433', 'user': 'ada'}
conninfo make: "host=example.com dbname=app password='p w'"
conninfo bad: ProgrammingError missing "=" after "host" in connection info string

unique violation sqlstate: '23505'
undefined table sqlstate: '42P01'
dump object: ProgrammingError cannot adapt type 'object' using placeholder '%t' (format: TEXT)
```

## Diffs (consecutive eras)

--- stdout: 2021 (psycopg 3.1.12 (earliest cp312 binary; 2021 3.0.7 binary uninstallable on 3.12)) → 2024 (psycopg 3.2.3) ---
--- 2021 (psycopg 3.1.12 (earliest cp312 binary; 2021 3.0.7 binary uninstallable on 3.12)) stdout
+++ 2024 (psycopg 3.2.3) stdout
@@ -10,7 +10,7 @@
 dump date: bytearray(b'2021-01-02')
 dump datetime: bytearray(b'<time>')
 dump uuid: b'0000000000000000000000000000002a'
-identifier: ValueError a connection is necessary for Identifier
+identifier: '"weird""name"'
 literal: "'o''clock'"
 placeholder: '%(name)s'
 conninfo parse: {'dbname': 'app', 'host': 'example.com', 'port': '5433', 'user': 'ada'}

--- stderr: 2021 (psycopg 3.1.12 (earliest cp312 binary; 2021 3.0.7 binary uninstallable on 3.12)) → 2024 (psycopg 3.2.3): identical ---

--- stdout: 2024 (psycopg 3.2.3) → 2026 (psycopg 3.3.11): identical ---

--- stderr: 2024 (psycopg 3.2.3) → 2026 (psycopg 3.3.11): identical ---

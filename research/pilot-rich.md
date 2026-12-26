# dep-time-machine report

Snippet: `research/probes/rich_probe.py`  ·  Eras: `research/probes/eras_rich.json`

# dep-time-machine results

## Summary

Era               | Exit | Stdout   | Stderr  | Warnings | Time  | Installed    
----------------- | ---- | -------- | ------- | -------- | ----- | -------------
2021 (rich 10.16) | 0    | 19 lines | 0 lines | 0        | 0.27s | rich==10.16.1
2024 (rich 13.9)  | 0    | 19 lines | 0 lines | 0        | 0.14s | rich==13.9.4 
2026 (rich 15.0)  | 0    | 19 lines | 0 lines | 0        | 0.2s  | rich==15.0.0 

## Warnings

No warnings captured in stderr.

## 2021 (rich 10.16)

Exit code: 0  |  0.27s  |  rich==10.16.1

### stdout
```
text: 'hello rich\n'
markup: 'bold and green\n'
table:
       Eras        
┏━━━━━━┳━━━━━━━━━━┓
┃ Era  ┃ Warnings ┃
┡━━━━━━╇━━━━━━━━━━┩
│ 2021 │        0 │
│ 2024 │        4 │
└──────┴──────────┘

panel:
╭────────────────── Verdict ───────────────────╮
│ drift detected                               │
╰──────────────────────────────────────────────╯

escape: \[not a tag]
wrap: 'the quick brown fox jumps over the lazy dog \nagain and again\n'
bad markup: no error
```

## 2024 (rich 13.9)

Exit code: 0  |  0.14s  |  rich==13.9.4

### stdout
```
text: 'hello rich\n'
markup: 'bold and green\n'
table:
       Eras        
┏━━━━━━┳━━━━━━━━━━┓
┃ Era  ┃ Warnings ┃
┡━━━━━━╇━━━━━━━━━━┩
│ 2021 │        0 │
│ 2024 │        4 │
└──────┴──────────┘

panel:
╭────────────────── Verdict ───────────────────╮
│ drift detected                               │
╰──────────────────────────────────────────────╯

escape: \[not a tag]
wrap: 'the quick brown fox jumps over the lazy dog \nagain and again\n'
bad markup: no error
```

## 2026 (rich 15.0)

Exit code: 0  |  0.2s  |  rich==15.0.0

### stdout
```
text: 'hello rich\n'
markup: 'bold and green\n'
table:
       Eras        
┏━━━━━━┳━━━━━━━━━━┓
┃ Era  ┃ Warnings ┃
┡━━━━━━╇━━━━━━━━━━┩
│ 2021 │        0 │
│ 2024 │        4 │
└──────┴──────────┘

panel:
╭────────────────── Verdict ───────────────────╮
│ drift detected                               │
╰──────────────────────────────────────────────╯

escape: \[not a tag]
wrap: 'the quick brown fox jumps over the lazy dog \nagain and again\n'
bad markup: no error
```

## Diffs (consecutive eras)

--- stdout: 2021 (rich 10.16) → 2024 (rich 13.9): identical ---

--- stderr: 2021 (rich 10.16) → 2024 (rich 13.9): identical ---

--- stdout: 2024 (rich 13.9) → 2026 (rich 15.0): identical ---

--- stderr: 2024 (rich 13.9) → 2026 (rich 15.0): identical ---

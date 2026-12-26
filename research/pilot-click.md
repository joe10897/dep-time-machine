# dep-time-machine report

Snippet: `research/probes/click_probe.py`  ·  Eras: `research/probes/eras_click.json`

# dep-time-machine results

## Summary

Era              | Exit | Stdout   | Stderr  | Warnings | Time  | Installed   
---------------- | ---- | -------- | ------- | -------- | ----- | ------------
2021 (click 8.0) | 0    | 10 lines | 0 lines | 0        | 0.09s | click==8.0.3
2024 (click 8.1) | 0    | 10 lines | 0 lines | 0        | 0.08s | click==8.1.7
2026 (click 8.5) | 0    | 10 lines | 0 lines | 0        | 0.1s  | click==8.5.1

## Warnings

No warnings captured in stderr.

## 2021 (click 8.0)

Exit code: 0  |  0.09s  |  click==8.0.3

### stdout
```
basic exit: 0
basic out: 'Hello Ada!\nHello Ada!\nextra=x\n'
help exit: 0
help out: 'Usage: hello [OPTIONS] [EXTRA]\n\nOptions:\n  --count INTEGER  Number of greetings.\n  --name TEXT      Who to greet.\n  --help           Show this message and exit.\n'
bad value exit: 2
bad value out: "Usage: hello [OPTIONS] [EXTRA]\nTry 'hello --help' for help.\n\nError: Invalid value for '--count': 'notanint' is not a valid integer.\n"
unknown opt exit: 2
unknown opt out: "Usage: hello [OPTIONS] [EXTRA]\nTry 'hello --help' for help.\n\nError: No such option: --nope Did you mean --name?\n"
styled repr: '\x1b[31m\x1b[1mwarning\x1b[0m'
unstyled: warning
```

## 2024 (click 8.1)

Exit code: 0  |  0.08s  |  click==8.1.7

### stdout
```
basic exit: 0
basic out: 'Hello Ada!\nHello Ada!\nextra=x\n'
help exit: 0
help out: 'Usage: hello [OPTIONS] [EXTRA]\n\nOptions:\n  --count INTEGER  Number of greetings.\n  --name TEXT      Who to greet.\n  --help           Show this message and exit.\n'
bad value exit: 2
bad value out: "Usage: hello [OPTIONS] [EXTRA]\nTry 'hello --help' for help.\n\nError: Invalid value for '--count': 'notanint' is not a valid integer.\n"
unknown opt exit: 2
unknown opt out: "Usage: hello [OPTIONS] [EXTRA]\nTry 'hello --help' for help.\n\nError: No such option: --nope Did you mean --name?\n"
styled repr: '\x1b[31m\x1b[1mwarning\x1b[0m'
unstyled: warning
```

## 2026 (click 8.5)

Exit code: 0  |  0.1s  |  click==8.5.1

### stdout
```
basic exit: 0
basic out: 'Hello Ada!\nHello Ada!\nextra=x\n'
help exit: 0
help out: 'Usage: hello [OPTIONS] [EXTRA]\n\nOptions:\n  --count INTEGER  Number of greetings.\n  --name TEXT      Who to greet.\n  --help           Show this message and exit.\n'
bad value exit: 2
bad value out: "Usage: hello [OPTIONS] [EXTRA]\nTry 'hello --help' for help.\n\nError: Invalid value for '--count': 'notanint' is not a valid integer.\n"
unknown opt exit: 2
unknown opt out: "Usage: hello [OPTIONS] [EXTRA]\nTry 'hello --help' for help.\n\nError: No such option '--nope'. Did you mean '--name'?\n"
styled repr: '\x1b[31m\x1b[1mwarning\x1b[0m'
unstyled: warning
```

## Diffs (consecutive eras)

--- stdout: 2021 (click 8.0) → 2024 (click 8.1): identical ---

--- stderr: 2021 (click 8.0) → 2024 (click 8.1): identical ---

--- stdout: 2024 (click 8.1) → 2026 (click 8.5) ---
--- 2024 (click 8.1) stdout
+++ 2026 (click 8.5) stdout
@@ -5,6 +5,6 @@
 bad value exit: 2
 bad value out: "Usage: hello [OPTIONS] [EXTRA]\nTry 'hello --help' for help.\n\nError: Invalid value for '--count': 'notanint' is not a valid integer.\n"
 unknown opt exit: 2
-unknown opt out: "Usage: hello [OPTIONS] [EXTRA]\nTry 'hello --help' for help.\n\nError: No such option: --nope Did you mean --name?\n"
+unknown opt out: "Usage: hello [OPTIONS] [EXTRA]\nTry 'hello --help' for help.\n\nError: No such option '--nope'. Did you mean '--name'?\n"
 styled repr: '\x1b[31m\x1b[1mwarning\x1b[0m'
 unstyled: warning

--- stderr: 2024 (click 8.1) → 2026 (click 8.5): identical ---

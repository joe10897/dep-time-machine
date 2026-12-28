# dep-time-machine report

Snippet: `research/probes/click_probe.py`  ·  Eras: `research/probes/eras_click_multi.json`

# dep-time-machine results

## Summary

Era                  | Exit | Stdout   | Stderr  | Warnings | Time  | Installed   
-------------------- | ---- | -------- | ------- | -------- | ----- | ------------
v8_0_0 (click 8.0.0) | 0    | 10 lines | 0 lines | 0        | 0.17s | click==8.0.0
v8_0_3 (click 8.0.3) | 0    | 10 lines | 0 lines | 0        | 0.1s  | click==8.0.3
v8_1_2 (click 8.1.2) | 0    | 10 lines | 0 lines | 0        | 0.11s | click==8.1.2
v8_1_3 (click 8.1.3) | 0    | 10 lines | 0 lines | 0        | 0.1s  | click==8.1.3
v8_1_4 (click 8.1.4) | 0    | 10 lines | 0 lines | 0        | 0.1s  | click==8.1.4
v8_1_7 (click 8.1.7) | 0    | 10 lines | 0 lines | 0        | 0.09s | click==8.1.7
v8_1_8 (click 8.1.8) | 0    | 10 lines | 0 lines | 0        | 0.11s | click==8.1.8
v8_2_0 (click 8.2.0) | 0    | 10 lines | 0 lines | 0        | 0.12s | click==8.2.0
v8_2_1 (click 8.2.1) | 0    | 10 lines | 0 lines | 0        | 0.13s | click==8.2.1
v8_3_1 (click 8.3.1) | 0    | 10 lines | 0 lines | 0        | 0.12s | click==8.3.1
v8_4_0 (click 8.4.0) | 0    | 10 lines | 0 lines | 0        | 0.13s | click==8.4.0
v8_5_1 (click 8.5.1) | 0    | 10 lines | 0 lines | 0        | 0.09s | click==8.5.1

## Warnings

No warnings captured in stderr.

## v8_0_0 (click 8.0.0)

Exit code: 0  |  0.17s  |  click==8.0.0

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

## v8_0_3 (click 8.0.3)

Exit code: 0  |  0.1s  |  click==8.0.3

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

## v8_1_2 (click 8.1.2)

Exit code: 0  |  0.11s  |  click==8.1.2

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

## v8_1_3 (click 8.1.3)

Exit code: 0  |  0.1s  |  click==8.1.3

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

## v8_1_4 (click 8.1.4)

Exit code: 0  |  0.1s  |  click==8.1.4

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

## v8_1_7 (click 8.1.7)

Exit code: 0  |  0.09s  |  click==8.1.7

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

## v8_1_8 (click 8.1.8)

Exit code: 0  |  0.11s  |  click==8.1.8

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

## v8_2_0 (click 8.2.0)

Exit code: 0  |  0.12s  |  click==8.2.0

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

## v8_2_1 (click 8.2.1)

Exit code: 0  |  0.13s  |  click==8.2.1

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

## v8_3_1 (click 8.3.1)

Exit code: 0  |  0.12s  |  click==8.3.1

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

## v8_4_0 (click 8.4.0)

Exit code: 0  |  0.13s  |  click==8.4.0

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

## v8_5_1 (click 8.5.1)

Exit code: 0  |  0.09s  |  click==8.5.1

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

--- stdout: v8_0_0 (click 8.0.0) → v8_0_3 (click 8.0.3): identical ---

--- stderr: v8_0_0 (click 8.0.0) → v8_0_3 (click 8.0.3): identical ---

--- stdout: v8_0_3 (click 8.0.3) → v8_1_2 (click 8.1.2): identical ---

--- stderr: v8_0_3 (click 8.0.3) → v8_1_2 (click 8.1.2): identical ---

--- stdout: v8_1_2 (click 8.1.2) → v8_1_3 (click 8.1.3): identical ---

--- stderr: v8_1_2 (click 8.1.2) → v8_1_3 (click 8.1.3): identical ---

--- stdout: v8_1_3 (click 8.1.3) → v8_1_4 (click 8.1.4): identical ---

--- stderr: v8_1_3 (click 8.1.3) → v8_1_4 (click 8.1.4): identical ---

--- stdout: v8_1_4 (click 8.1.4) → v8_1_7 (click 8.1.7): identical ---

--- stderr: v8_1_4 (click 8.1.4) → v8_1_7 (click 8.1.7): identical ---

--- stdout: v8_1_7 (click 8.1.7) → v8_1_8 (click 8.1.8): identical ---

--- stderr: v8_1_7 (click 8.1.7) → v8_1_8 (click 8.1.8): identical ---

--- stdout: v8_1_8 (click 8.1.8) → v8_2_0 (click 8.2.0): identical ---

--- stderr: v8_1_8 (click 8.1.8) → v8_2_0 (click 8.2.0): identical ---

--- stdout: v8_2_0 (click 8.2.0) → v8_2_1 (click 8.2.1): identical ---

--- stderr: v8_2_0 (click 8.2.0) → v8_2_1 (click 8.2.1): identical ---

--- stdout: v8_2_1 (click 8.2.1) → v8_3_1 (click 8.3.1): identical ---

--- stderr: v8_2_1 (click 8.2.1) → v8_3_1 (click 8.3.1): identical ---

--- stdout: v8_3_1 (click 8.3.1) → v8_4_0 (click 8.4.0) ---
--- v8_3_1 (click 8.3.1) stdout
+++ v8_4_0 (click 8.4.0) stdout
@@ -5,6 +5,6 @@
 bad value exit: 2
 bad value out: "Usage: hello [OPTIONS] [EXTRA]\nTry 'hello --help' for help.\n\nError: Invalid value for '--count': 'notanint' is not a valid integer.\n"
 unknown opt exit: 2
-unknown opt out: "Usage: hello [OPTIONS] [EXTRA]\nTry 'hello --help' for help.\n\nError: No such option: --nope Did you mean --name?\n"
+unknown opt out: "Usage: hello [OPTIONS] [EXTRA]\nTry 'hello --help' for help.\n\nError: No such option '--nope'. Did you mean '--name'?\n"
 styled repr: '\x1b[31m\x1b[1mwarning\x1b[0m'
 unstyled: warning

--- stderr: v8_3_1 (click 8.3.1) → v8_4_0 (click 8.4.0): identical ---

--- stdout: v8_4_0 (click 8.4.0) → v8_5_1 (click 8.5.1): identical ---

--- stderr: v8_4_0 (click 8.4.0) → v8_5_1 (click 8.5.1): identical ---

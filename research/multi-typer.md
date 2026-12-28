# dep-time-machine report

Snippet: `research/probes/typer_probe.py`  ·  Eras: `research/probes/eras_typer_multi.json`

# dep-time-machine results

## Summary

Era                    | Exit | Stdout   | Stderr  | Warnings | Time  | Installed                  
---------------------- | ---- | -------- | ------- | -------- | ----- | ---------------------------
v0_4_0 (typer 0.4.0)   | 0    | 10 lines | 0 lines | 0        | 0.26s | typer==0.4.0, click==8.0.3 
v0_4_1 (typer 0.4.1)   | 0    | 10 lines | 0 lines | 0        | 0.22s | typer==0.4.1, click==8.0.3 
v0_6_1 (typer 0.6.1)   | 0    | 10 lines | 0 lines | 0        | 0.27s | typer==0.6.1, click==8.1.7 
v0_8_0 (typer 0.8.0)   | 0    | 10 lines | 0 lines | 0        | 0.14s | typer==0.8.0, click==8.1.7 
v0_9_0 (typer 0.9.0)   | 0    | 10 lines | 0 lines | 0        | 0.11s | typer==0.9.0, click==8.1.7 
v0_9_1 (typer 0.9.1)   | 0    | 10 lines | 0 lines | 0        | 0.13s | typer==0.9.1, click==8.1.7 
v0_12_4 (typer 0.12.4) | 0    | 10 lines | 0 lines | 0        | 0.24s | typer==0.12.4, click==8.1.7
v0_15_2 (typer 0.15.2) | 0    | 10 lines | 0 lines | 0        | 0.26s | typer==0.15.2, click==8.1.7
v0_16_1 (typer 0.16.1) | 0    | 10 lines | 4 lines | 2        | 0.29s | typer==0.16.1              
v0_21_1 (typer 0.21.1) | 0    | 10 lines | 4 lines | 2        | 0.23s | typer==0.21.1              
v0_26_8 (typer 0.26.8) | 0    | 10 lines | 0 lines | 0        | 0.26s | typer==0.26.8              
v0_30_3 (typer 0.30.3) | 0    | 10 lines | 0 lines | 0        | 0.47s | typer==0.30.3              

## Warnings

- v0_4_0 (typer 0.4.0): no warnings
- v0_4_1 (typer 0.4.1): no warnings
- v0_6_1 (typer 0.6.1): no warnings
- v0_8_0 (typer 0.8.0): no warnings
- v0_9_0 (typer 0.9.0): no warnings
- v0_9_1 (typer 0.9.1): no warnings
- v0_12_4 (typer 0.12.4): no warnings
- v0_15_2 (typer 0.15.2): no warnings
- v0_16_1 (typer 0.16.1): 2 warning(s) (DeprecationWarning x2)
  - DeprecationWarning: 'click.utils.get_binary_stream' is deprecated and will be removed in Click 9.0.
  - DeprecationWarning: 'click.utils.get_text_stream' is deprecated and will be removed in Click 9.0.
- v0_21_1 (typer 0.21.1): 2 warning(s) (DeprecationWarning x2)
  - DeprecationWarning: 'click.utils.get_binary_stream' is deprecated and will be removed in Click 9.0.
  - DeprecationWarning: 'click.utils.get_text_stream' is deprecated and will be removed in Click 9.0.
- v0_26_8 (typer 0.26.8): no warnings
- v0_30_3 (typer 0.30.3): no warnings
- New in v0_16_1 (typer 0.16.1): DeprecationWarning: 'click.utils.get_binary_stream' is deprecated and will be removed in Click 9.0.
- New in v0_16_1 (typer 0.16.1): DeprecationWarning: 'click.utils.get_text_stream' is deprecated and will be removed in Click 9.0.
- Gone in v0_26_8 (typer 0.26.8): DeprecationWarning: 'click.utils.get_binary_stream' is deprecated and will be removed in Click 9.0.
- Gone in v0_26_8 (typer 0.26.8): DeprecationWarning: 'click.utils.get_text_stream' is deprecated and will be removed in Click 9.0.

## v0_4_0 (typer 0.4.0)

Exit code: 0  |  0.26s  |  typer==0.4.0, click==8.0.3

### stdout
```
basic exit: 0
basic out: 'Hello Ada!\nHello Ada!\n'
help exit: 0
help out: 'Usage: hello [OPTIONS]\n\nOptions:\n  --name TEXT                     [default: world]\n  --count INTEGER                 [default: 1]\n  --install-completion [bash|zsh|fish|powershell|pwsh]\n                                  Install completion for the specified shell.\n  --show-completion [bash|zsh|fish|powershell|pwsh]\n                                  Show completion for the specified shell, to\n                                  copy it or customize the installation.\n  --help                          Show this message and exit.\n'
bad value exit: 2
bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n\nError: Invalid value for '--count': 'notanint' is not a valid integer.\n"
unknown opt exit: 2
unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n\nError: No such option: --nope Did you mean --name?\n"
defaults exit: 0
defaults out: 'Hello world!\n'
```

## v0_4_1 (typer 0.4.1)

Exit code: 0  |  0.22s  |  typer==0.4.1, click==8.0.3

### stdout
```
basic exit: 0
basic out: 'Hello Ada!\nHello Ada!\n'
help exit: 0
help out: 'Usage: hello [OPTIONS]\n\nOptions:\n  --name TEXT                     [default: world]\n  --count INTEGER                 [default: 1]\n  --install-completion [bash|zsh|fish|powershell|pwsh]\n                                  Install completion for the specified shell.\n  --show-completion [bash|zsh|fish|powershell|pwsh]\n                                  Show completion for the specified shell, to\n                                  copy it or customize the installation.\n  --help                          Show this message and exit.\n'
bad value exit: 2
bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n\nError: Invalid value for '--count': 'notanint' is not a valid integer.\n"
unknown opt exit: 2
unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n\nError: No such option: --nope Did you mean --name?\n"
defaults exit: 0
defaults out: 'Hello world!\n'
```

## v0_6_1 (typer 0.6.1)

Exit code: 0  |  0.27s  |  typer==0.6.1, click==8.1.7

### stdout
```
basic exit: 0
basic out: 'Hello Ada!\nHello Ada!\n'
help exit: 0
help out: 'Usage: hello [OPTIONS]\n\nOptions:\n  --name TEXT                     [default: world]\n  --count INTEGER                 [default: 1]\n  --install-completion [bash|zsh|fish|powershell|pwsh]\n                                  Install completion for the specified shell.\n  --show-completion [bash|zsh|fish|powershell|pwsh]\n                                  Show completion for the specified shell, to\n                                  copy it or customize the installation.\n  --help                          Show this message and exit.\n'
bad value exit: 2
bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n\nError: Invalid value for '--count': 'notanint' is not a valid integer.\n"
unknown opt exit: 2
unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n\nError: No such option: --nope Did you mean --name?\n"
defaults exit: 0
defaults out: 'Hello world!\n'
```

## v0_8_0 (typer 0.8.0)

Exit code: 0  |  0.14s  |  typer==0.8.0, click==8.1.7

### stdout
```
basic exit: 0
basic out: 'Hello Ada!\nHello Ada!\n'
help exit: 0
help out: 'Usage: hello [OPTIONS]\n\nOptions:\n  --name TEXT                     [default: world]\n  --count INTEGER                 [default: 1]\n  --install-completion [bash|zsh|fish|powershell|pwsh]\n                                  Install completion for the specified shell.\n  --show-completion [bash|zsh|fish|powershell|pwsh]\n                                  Show completion for the specified shell, to\n                                  copy it or customize the installation.\n  --help                          Show this message and exit.\n'
bad value exit: 2
bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n\nError: Invalid value for '--count': 'notanint' is not a valid integer.\n"
unknown opt exit: 2
unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n\nError: No such option: --nope Did you mean --name?\n"
defaults exit: 0
defaults out: 'Hello world!\n'
```

## v0_9_0 (typer 0.9.0)

Exit code: 0  |  0.11s  |  typer==0.9.0, click==8.1.7

### stdout
```
basic exit: 0
basic out: 'Hello Ada!\nHello Ada!\n'
help exit: 0
help out: 'Usage: hello [OPTIONS]\n\nOptions:\n  --name TEXT                     [default: world]\n  --count INTEGER                 [default: 1]\n  --install-completion [bash|zsh|fish|powershell|pwsh]\n                                  Install completion for the specified shell.\n  --show-completion [bash|zsh|fish|powershell|pwsh]\n                                  Show completion for the specified shell, to\n                                  copy it or customize the installation.\n  --help                          Show this message and exit.\n'
bad value exit: 2
bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n\nError: Invalid value for '--count': 'notanint' is not a valid integer.\n"
unknown opt exit: 2
unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n\nError: No such option: --nope Did you mean --name?\n"
defaults exit: 0
defaults out: 'Hello world!\n'
```

## v0_9_1 (typer 0.9.1)

Exit code: 0  |  0.13s  |  typer==0.9.1, click==8.1.7

### stdout
```
basic exit: 0
basic out: 'Hello Ada!\nHello Ada!\n'
help exit: 0
help out: 'Usage: hello [OPTIONS]\n\nOptions:\n  --name TEXT                     [default: world]\n  --count INTEGER                 [default: 1]\n  --install-completion [bash|zsh|fish|powershell|pwsh]\n                                  Install completion for the specified shell.\n  --show-completion [bash|zsh|fish|powershell|pwsh]\n                                  Show completion for the specified shell, to\n                                  copy it or customize the installation.\n  --help                          Show this message and exit.\n'
bad value exit: 2
bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n\nError: Invalid value for '--count': 'notanint' is not a valid integer.\n"
unknown opt exit: 2
unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n\nError: No such option: --nope Did you mean --name?\n"
defaults exit: 0
defaults out: 'Hello world!\n'
```

## v0_12_4 (typer 0.12.4)

Exit code: 0  |  0.24s  |  typer==0.12.4, click==8.1.7

### stdout
```
basic exit: 0
basic out: 'Hello Ada!\nHello Ada!\n'
help exit: 0
help out: '                                                                                \n Usage: hello [OPTIONS]                                                         \n                                                                                \n╭─ Options ────────────────────────────────────────────────────────────────────╮\n│ --name                      TEXT     [default: world]                        │\n│ --count                     INTEGER  [default: 1]                            │\n│ --install-completion                 Install completion for the current      │\n│                                      shell.                                  │\n│ --show-completion                    Show completion for the current shell,  │\n│                                      to copy it or customize the             │\n│                                      installation.                           │\n│ --help                               Show this message and exit.             │\n╰──────────────────────────────────────────────────────────────────────────────╯\n\n'
bad value exit: 2
bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ Invalid value for '--count': 'notanint' is not a valid integer.              │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
unknown opt exit: 2
unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ No such option: --nope Did you mean --name?                                  │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
defaults exit: 0
defaults out: 'Hello world!\n'
```

## v0_15_2 (typer 0.15.2)

Exit code: 0  |  0.26s  |  typer==0.15.2, click==8.1.7

### stdout
```
basic exit: 0
basic out: 'Hello Ada!\nHello Ada!\n'
help exit: 0
help out: '                                                                                \n Usage: hello [OPTIONS]                                                         \n                                                                                \n╭─ Options ────────────────────────────────────────────────────────────────────╮\n│ --name                      TEXT     [default: world]                        │\n│ --count                     INTEGER  [default: 1]                            │\n│ --install-completion                 Install completion for the current      │\n│                                      shell.                                  │\n│ --show-completion                    Show completion for the current shell,  │\n│                                      to copy it or customize the             │\n│                                      installation.                           │\n│ --help                               Show this message and exit.             │\n╰──────────────────────────────────────────────────────────────────────────────╯\n\n'
bad value exit: 2
bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ Invalid value for '--count': 'notanint' is not a valid integer.              │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
unknown opt exit: 2
unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ No such option: --nope Did you mean --name?                                  │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
defaults exit: 0
defaults out: 'Hello world!\n'
```

## v0_16_1 (typer 0.16.1)

Exit code: 0  |  0.29s  |  typer==0.16.1

### stdout
```
basic exit: 0
basic out: 'Hello Ada!\nHello Ada!\n'
help exit: 0
help out: '                                                                                \n Usage: hello [OPTIONS]                                                         \n                                                                                \n╭─ Options ────────────────────────────────────────────────────────────────────╮\n│ --name                      TEXT     [default: world]                        │\n│ --count                     INTEGER  [default: 1]                            │\n│ --install-completion                 Install completion for the current      │\n│                                      shell.                                  │\n│ --show-completion                    Show completion for the current shell,  │\n│                                      to copy it or customize the             │\n│                                      installation.                           │\n│ --help                               Show this message and exit.             │\n╰──────────────────────────────────────────────────────────────────────────────╯\n\n'
bad value exit: 2
bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ Invalid value for '--count': 'notanint' is not a valid integer.              │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
unknown opt exit: 2
unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ No such option '--nope'. Did you mean '--name'?                              │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
defaults exit: 0
defaults out: 'Hello world!\n'
```

### stderr
```
/home/hatch/.cache/dep-time-machine/venvs/e439734f9768385d/lib/python3.12/site-packages/typer/__init__.py:24: DeprecationWarning: 'click.utils.get_binary_stream' is deprecated and will be removed in Click 9.0.
  from click.utils import get_binary_stream as get_binary_stream
/home/hatch/.cache/dep-time-machine/venvs/e439734f9768385d/lib/python3.12/site-packages/typer/__init__.py:25: DeprecationWarning: 'click.utils.get_text_stream' is deprecated and will be removed in Click 9.0.
  from click.utils import get_text_stream as get_text_stream
```

## v0_21_1 (typer 0.21.1)

Exit code: 0  |  0.23s  |  typer==0.21.1

### stdout
```
basic exit: 0
basic out: 'Hello Ada!\nHello Ada!\n'
help exit: 0
help out: '                                                                                \n Usage: hello [OPTIONS]                                                         \n                                                                                \n╭─ Options ────────────────────────────────────────────────────────────────────╮\n│ --name                      TEXT     [default: world]                        │\n│ --count                     INTEGER  [default: 1]                            │\n│ --install-completion                 Install completion for the current      │\n│                                      shell.                                  │\n│ --show-completion                    Show completion for the current shell,  │\n│                                      to copy it or customize the             │\n│                                      installation.                           │\n│ --help                               Show this message and exit.             │\n╰──────────────────────────────────────────────────────────────────────────────╯\n\n'
bad value exit: 2
bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ Invalid value for '--count': 'notanint' is not a valid integer.              │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
unknown opt exit: 2
unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ No such option '--nope'. Did you mean '--name'?                              │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
defaults exit: 0
defaults out: 'Hello world!\n'
```

### stderr
```
/home/hatch/.cache/dep-time-machine/venvs/8d61d013a34b4932/lib/python3.12/site-packages/typer/__init__.py:24: DeprecationWarning: 'click.utils.get_binary_stream' is deprecated and will be removed in Click 9.0.
  from click.utils import get_binary_stream as get_binary_stream
/home/hatch/.cache/dep-time-machine/venvs/8d61d013a34b4932/lib/python3.12/site-packages/typer/__init__.py:25: DeprecationWarning: 'click.utils.get_text_stream' is deprecated and will be removed in Click 9.0.
  from click.utils import get_text_stream as get_text_stream
```

## v0_26_8 (typer 0.26.8)

Exit code: 0  |  0.26s  |  typer==0.26.8

### stdout
```
basic exit: 0
basic out: 'Hello Ada!\nHello Ada!\n'
help exit: 0
help out: '                                                                                \n Usage: hello [OPTIONS]                                                         \n                                                                                \n╭─ Options ────────────────────────────────────────────────────────────────────╮\n│ --name                      TEXT     [default: world]                        │\n│ --count                     INTEGER  [default: 1]                            │\n│ --install-completion                 Install completion for the current      │\n│                                      shell.                                  │\n│ --show-completion                    Show completion for the current shell,  │\n│                                      to copy it or customize the             │\n│                                      installation.                           │\n│ --help                               Show this message and exit.             │\n╰──────────────────────────────────────────────────────────────────────────────╯\n\n'
bad value exit: 2
bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ Invalid value for '--count': 'notanint' is not a valid integer.              │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
unknown opt exit: 2
unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ No such option: --nope (Possible options: --name)                            │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
defaults exit: 0
defaults out: 'Hello world!\n'
```

## v0_30_3 (typer 0.30.3)

Exit code: 0  |  0.47s  |  typer==0.30.3

### stdout
```
basic exit: 0
basic out: 'Hello Ada!\nHello Ada!\n'
help exit: 0
help out: '                                                                                \n Usage: hello [OPTIONS]                                                         \n                                                                                \n╭─ Options ────────────────────────────────────────────────────────────────────╮\n│ --name                      <str>   [default: world]                         │\n│ --count                     <int>   [default: 1]                             │\n│ --install-completion        <bool>  Install completion for the current       │\n│                                     shell.                                   │\n│ --show-completion           <bool>  Show completion for the current shell,   │\n│                                     to copy it or customize the              │\n│                                     installation.                            │\n│ --help                      <bool>  Show this message and exit.              │\n╰──────────────────────────────────────────────────────────────────────────────╯\n\n'
bad value exit: 2
bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ Invalid value for '--count': Input should be a valid integer, unable to      │\n│ parse string as an integer                                                   │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
unknown opt exit: 2
unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ No such option: --nope (Possible options: --name)                            │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
defaults exit: 0
defaults out: 'Hello world!\n'
```

## Diffs (consecutive eras)

--- stdout: v0_4_0 (typer 0.4.0) → v0_4_1 (typer 0.4.1): identical ---

--- stderr: v0_4_0 (typer 0.4.0) → v0_4_1 (typer 0.4.1): identical ---

--- stdout: v0_4_1 (typer 0.4.1) → v0_6_1 (typer 0.6.1): identical ---

--- stderr: v0_4_1 (typer 0.4.1) → v0_6_1 (typer 0.6.1): identical ---

--- stdout: v0_6_1 (typer 0.6.1) → v0_8_0 (typer 0.8.0): identical ---

--- stderr: v0_6_1 (typer 0.6.1) → v0_8_0 (typer 0.8.0): identical ---

--- stdout: v0_8_0 (typer 0.8.0) → v0_9_0 (typer 0.9.0): identical ---

--- stderr: v0_8_0 (typer 0.8.0) → v0_9_0 (typer 0.9.0): identical ---

--- stdout: v0_9_0 (typer 0.9.0) → v0_9_1 (typer 0.9.1): identical ---

--- stderr: v0_9_0 (typer 0.9.0) → v0_9_1 (typer 0.9.1): identical ---

--- stdout: v0_9_1 (typer 0.9.1) → v0_12_4 (typer 0.12.4) ---
--- v0_9_1 (typer 0.9.1) stdout
+++ v0_12_4 (typer 0.12.4) stdout
@@ -1,10 +1,10 @@
 basic exit: 0
 basic out: 'Hello Ada!\nHello Ada!\n'
 help exit: 0
-help out: 'Usage: hello [OPTIONS]\n\nOption<path>  --name TEXT                     [default: world]\n  --count INTEGER                 [default: 1]\n  --install-completion [bash|zsh|fish|powershell|pwsh]\n                                  Install completion for the specified shell.\n  --show-completion [bash|zsh|fish|powershell|pwsh]\n                                  Show completion for the specified shell, to\n                                  copy it or customize the installation.\n  --help                          Show this message and exit.\n'
+help out: '                                                                                \n Usage: hello [OPTIONS]                                                         \n                                                                                \n╭─ Options ────────────────────────────────────────────────────────────────────╮\n│ --name                      TEXT     [default: world]                        │\n│ --count                     INTEGER  [default: 1]                            │\n│ --install-completion                 Install completion for the current      │\n│                                      shell.                                  │\n│ --show-completion                    Show completion for the current shell,  │\n│                                      to copy it or customize the             │\n│                                      installation.                           │\n│ --help                               Show this message and exit.             │\n╰──────────────────────────────────────────────────────────────────────────────╯\n\n'
 bad value exit: 2
-bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n\nError: Invalid value for '--count': 'notanint' is not a valid integer.\n"
+bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ Invalid value for '--count': 'notanint' is not a valid integer.              │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
 unknown opt exit: 2
-unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n\nError: No such option: --nope Did you mean --name?\n"
+unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ No such option: --nope Did you mean --name?                                  │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
 defaults exit: 0
 defaults out: 'Hello world!\n'

--- stderr: v0_9_1 (typer 0.9.1) → v0_12_4 (typer 0.12.4): identical ---

--- stdout: v0_12_4 (typer 0.12.4) → v0_15_2 (typer 0.15.2): identical ---

--- stderr: v0_12_4 (typer 0.12.4) → v0_15_2 (typer 0.15.2): identical ---

--- stdout: v0_15_2 (typer 0.15.2) → v0_16_1 (typer 0.16.1) ---
--- v0_15_2 (typer 0.15.2) stdout
+++ v0_16_1 (typer 0.16.1) stdout
@@ -5,6 +5,6 @@
 bad value exit: 2
 bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ Invalid value for '--count': 'notanint' is not a valid integer.              │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
 unknown opt exit: 2
-unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ No such option: --nope Did you mean --name?                                  │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
+unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ No such option '--nope'. Did you mean '--name'?                              │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
 defaults exit: 0
 defaults out: 'Hello world!\n'

--- stderr: v0_15_2 (typer 0.15.2) → v0_16_1 (typer 0.16.1) ---
--- v0_15_2 (typer 0.15.2) stderr
+++ v0_16_1 (typer 0.16.1) stderr
@@ -0,0 +1,4 @@
+<path>:24: DeprecationWarning: 'click.utils.get_binary_stream' is deprecated and will be removed in Click 9.0.
+  from click.utils import get_binary_stream as get_binary_stream
+<path>:25: DeprecationWarning: 'click.utils.get_text_stream' is deprecated and will be removed in Click 9.0.
+  from click.utils import get_text_stream as get_text_stream

--- stdout: v0_16_1 (typer 0.16.1) → v0_21_1 (typer 0.21.1): identical ---

--- stderr: v0_16_1 (typer 0.16.1) → v0_21_1 (typer 0.21.1): identical ---

--- stdout: v0_21_1 (typer 0.21.1) → v0_26_8 (typer 0.26.8) ---
--- v0_21_1 (typer 0.21.1) stdout
+++ v0_26_8 (typer 0.26.8) stdout
@@ -5,6 +5,6 @@
 bad value exit: 2
 bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ Invalid value for '--count': 'notanint' is not a valid integer.              │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
 unknown opt exit: 2
-unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ No such option '--nope'. Did you mean '--name'?                              │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
+unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ No such option: --nope (Possible options: --name)                            │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
 defaults exit: 0
 defaults out: 'Hello world!\n'

--- stderr: v0_21_1 (typer 0.21.1) → v0_26_8 (typer 0.26.8) ---
--- v0_21_1 (typer 0.21.1) stderr
+++ v0_26_8 (typer 0.26.8) stderr
@@ -1,4 +0,0 @@
-<path>:24: DeprecationWarning: 'click.utils.get_binary_stream' is deprecated and will be removed in Click 9.0.
-  from click.utils import get_binary_stream as get_binary_stream
-<path>:25: DeprecationWarning: 'click.utils.get_text_stream' is deprecated and will be removed in Click 9.0.
-  from click.utils import get_text_stream as get_text_stream

--- stdout: v0_26_8 (typer 0.26.8) → v0_30_3 (typer 0.30.3) ---
--- v0_26_8 (typer 0.26.8) stdout
+++ v0_30_3 (typer 0.30.3) stdout
@@ -1,9 +1,9 @@
 basic exit: 0
 basic out: 'Hello Ada!\nHello Ada!\n'
 help exit: 0
-help out: '                                                                                \n Usage: hello [OPTIONS]                                                         \n                                                                                \n╭─ Options ────────────────────────────────────────────────────────────────────╮\n│ --name                      TEXT     [default: world]                        │\n│ --count                     INTEGER  [default: 1]                            │\n│ --install-completion                 Install completion for the current      │\n│                                      shell.                                  │\n│ --show-completion                    Show completion for the current shell,  │\n│                                      to copy it or customize the             │\n│                                      installation.                           │\n│ --help                               Show this message and exit.             │\n╰──────────────────────────────────────────────────────────────────────────────╯\n\n'
+help out: '                                                                                \n Usage: hello [OPTIONS]                                                         \n                                                                                \n╭─ Options ────────────────────────────────────────────────────────────────────╮\n│ --name                      <str>   [default: world]                         │\n│ --count                     <int>   [default: 1]                             │\n│ --install-completion        <bool>  Install completion for the current       │\n│                                     shell.                                   │\n│ --show-completion           <bool>  Show completion for the current shell,   │\n│                                     to copy it or customize the              │\n│                                     installation.                            │\n│ --help                      <bool>  Show this message and exit.              │\n╰──────────────────────────────────────────────────────────────────────────────╯\n\n'
 bad value exit: 2
-bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ Invalid value for '--count': 'notanint' is not a valid integer.              │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
+bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ Invalid value for '--count': Input should be a valid integer, unable to      │\n│ parse string as an integer                                                   │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
 unknown opt exit: 2
 unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ No such option: --nope (Possible options: --name)                            │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
 defaults exit: 0

--- stderr: v0_26_8 (typer 0.26.8) → v0_30_3 (typer 0.30.3): identical ---

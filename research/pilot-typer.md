# dep-time-machine report

Snippet: `research/probes/typer_probe.py`  ·  Eras: `research/probes/eras_typer.json`

# dep-time-machine results

## Summary

Era               | Exit | Stdout   | Stderr  | Warnings | Time  | Installed                  
----------------- | ---- | -------- | ------- | -------- | ----- | ---------------------------
2021 (typer 0.4)  | 0    | 10 lines | 0 lines | 0        | 0.1s  | typer==0.4.0, click==8.0.3 
2024 (typer 0.15) | 0    | 10 lines | 0 lines | 0        | 0.22s | typer==0.15.1, click==8.1.7
2026 (typer 0.30) | 0    | 10 lines | 0 lines | 0        | 0.51s | typer==0.30.1              

## Warnings

No warnings captured in stderr.

## 2021 (typer 0.4)

Exit code: 0  |  0.1s  |  typer==0.4.0, click==8.0.3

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

## 2024 (typer 0.15)

Exit code: 0  |  0.22s  |  typer==0.15.1, click==8.1.7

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

## 2026 (typer 0.30)

Exit code: 0  |  0.51s  |  typer==0.30.1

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

--- stdout: 2021 (typer 0.4) → 2024 (typer 0.15) ---
--- 2021 (typer 0.4) stdout
+++ 2024 (typer 0.15) stdout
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

--- stderr: 2021 (typer 0.4) → 2024 (typer 0.15): identical ---

--- stdout: 2024 (typer 0.15) → 2026 (typer 0.30) ---
--- 2024 (typer 0.15) stdout
+++ 2026 (typer 0.30) stdout
@@ -1,10 +1,10 @@
 basic exit: 0
 basic out: 'Hello Ada!\nHello Ada!\n'
 help exit: 0
-help out: '                                                                                \n Usage: hello [OPTIONS]                                                         \n                                                                                \n╭─ Options ────────────────────────────────────────────────────────────────────╮\n│ --name                      TEXT     [default: world]                        │\n│ --count                     INTEGER  [default: 1]                            │\n│ --install-completion                 Install completion for the current      │\n│                                      shell.                                  │\n│ --show-completion                    Show completion for the current shell,  │\n│                                      to copy it or customize the             │\n│                                      installation.                           │\n│ --help                               Show this message and exit.             │\n╰──────────────────────────────────────────────────────────────────────────────╯\n\n'
+help out: '                                                                                \n Usage: hello [OPTIONS]                                                         \n                                                                                \n╭─ Options ────────────────────────────────────────────────────────────────────╮\n│ --name                      <str>   [default: world]                         │\n│ --count                     <int>   [default: 1]                             │\n│ --install-completion        <bool>  Install completion for the current       │\n│                                     shell.                                   │\n│ --show-completion           <bool>  Show completion for the current shell,   │\n│                                     to copy it or customize the              │\n│                                     installation.                            │\n│ --help                      <bool>  Show this message and exit.              │\n╰──────────────────────────────────────────────────────────────────────────────╯\n\n'
 bad value exit: 2
-bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ Invalid value for '--count': 'notanint' is not a valid integer.              │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
+bad value out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ Invalid value for '--count': Input should be a valid integer, unable to      │\n│ parse string as an integer                                                   │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
 unknown opt exit: 2
-unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ No such option: --nope Did you mean --name?                                  │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
+unknown opt out: "Usage: hello [OPTIONS]\nTry 'hello --help' for help.\n╭─ Error ──────────────────────────────────────────────────────────────────────╮\n│ No such option: --nope (Possible options: --name)                            │\n╰──────────────────────────────────────────────────────────────────────────────╯\n"
 defaults exit: 0
 defaults out: 'Hello world!\n'

--- stderr: 2024 (typer 0.15) → 2026 (typer 0.30): identical ---

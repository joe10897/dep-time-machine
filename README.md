# dep-time-machine ⏳

[![Python >= 3.10](https://img.shields.io/badge/python-%3E%3D%203.10-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Version 0.1.0](https://img.shields.io/badge/version-0.1.0-green)](https://github.com/joe10897/dep-time-machine)

**Run the same Python snippet under different dependency versions — and see exactly what changed.**

Ever upgraded a library and wondered *"did this used to behave differently?"* dep-time-machine answers that in seconds: it spins up an isolated venv per era, installs that era's pinned dependencies, runs your snippet in each one, and shows you a side-by-side diff of stdout, stderr, and exit codes.

No Docker. Stdlib only. One command.

## The 30-second demo

```bash
pip install -e .
deptime run --snippet examples/demo.py --eras examples/eras.json
```

The demo validates one bad input with pydantic — under pydantic v1 (2021), v2.11 (2024), and v2.14 (2026). Same code, same input. Different error messages:

```
Running examples/demo.py under 3 era(s): 2021 (pydantic v1), 2024 (pydantic v2), 2026 (pydantic v2.14)
# dep-time-machine results

## Summary

Era                   | Exit | Stdout  | Stderr  | Time  | Installed
--------------------- | ---- | ------- | ------- | ----- | -----------------
2021 (pydantic v1)    | 0    | 4 lines | 0 lines | 0.1s  | pydantic==1.10.13
2024 (pydantic v2)    | 0    | 5 lines | 0 lines | 0.24s | pydantic==2.11.0
2026 (pydantic v2.14) | 0    | 5 lines | 0 lines | 0.25s | pydantic==2.14.4

## Diffs (consecutive eras)

--- stdout: 2021 (pydantic v1) → 2024 (pydantic v2) ---
-  value is not a valid integer (type=type_error.integer)
+  Input should be a valid integer, unable to parse string as an integer [type=int_parsing, input_value='not-a-number', input_type=str]
+    For further information visit https://errors.pydantic.dev/2.11/v/int_parsing

--- stdout: 2024 (pydantic v2) → 2026 (pydantic v2.14) ---
-    For further information visit https://errors.pydantic.dev/2.11/v/int_parsing
+    For further information visit https://errors.pydantic.dev/2.14/v/int_parsing
```

Both eras reject the input — but v1's message (`value is not a valid integer`) and v2's (`Input should be a valid integer… [type=int_parsing]`, plus a docs link) are different enough to break any code that parses error text. That's the kind of silent behaviour drift this tool surfaces. Between v2.11 and v2.14, only the version and the docs link moved — the tool shows that too, instead of hiding a no-change. Real output from a test run, ~26s end to end for 3 eras. A full copy lives in [`examples/sample-report.md`](examples/sample-report.md).

### Second demo: the API itself changed

```bash
deptime run --snippet examples/demo_api.py --eras examples/eras.json
```

`examples/demo_api.py` tries `.dict()` / `.model_dump()` / `.json()` / `.model_dump_json()` / `.schema()` / `.model_json_schema()` on the same model. In 2021, `model_dump()` and `model_dump_json()` are `AttributeError`; in 2024 and 2026 they work, while the old `.dict()` / `.json()` / `.schema()` calls still work but print deprecation warnings to stderr. Full output in [`examples/sample-report-api.md`](examples/sample-report-api.md).

### Third demo: BaseSettings moved out of pydantic

```bash
deptime run --snippet examples/demo_settings.py --eras examples/eras_settings.json
```

`examples/demo_settings.py` tries `from pydantic import BaseSettings` and `from pydantic_settings import BaseSettings`, then loads `APP_APP_NAME` / `APP_DEBUG` from the environment with whichever import works. In 2021, the pydantic import works and `pydantic-settings` isn't installed; in 2024 (pydantic 2.11.0 + pydantic-settings 2.5.2) and 2026 (pydantic 2.14.4 + pydantic-settings 2.13.0), the pydantic import raises `PydanticImportError` ("`BaseSettings` has been moved to the `pydantic-settings` package") while the `pydantic_settings` import works — and the env-var values (`from-env`, `True`) come through identically in all three eras. Full output in [`examples/sample-report-settings.md`](examples/sample-report-settings.md).

### Fourth demo: validators, config, and orm_mode

```bash
deptime run --snippet examples/demo_migration.py --eras examples/eras.json
```

`examples/demo_migration.py` tries the v1 style (`@validator`, `class Config` with `orm_mode = True`, `User.from_orm(...)`) and the v2 style (`@field_validator`, `model_config = ConfigDict(from_attributes=True)`, `User.model_validate(...)`) on the same model. In 2021 the v1 style works and the v2 style cannot even import `field_validator`. In 2024 and 2026 the v2 style works, while the v1 style warns on stderr (`@validator` deprecated, `orm_mode` renamed to `from_attributes`, `from_orm` deprecated) and then fails with `PydanticUserError: You must set the config attribute 'from_attributes=True' to use from_orm` — `orm_mode = True` alone no longer gets you there. The 2026 era also adds a class-based-config deprecation warning that 2024 does not print. Full output in [`examples/sample-report-migration.md`](examples/sample-report-migration.md).

Pairing note: a tool like `bump-pydantic` can rewrite v1 code to v2 style automatically; dep-time-machine is the check before and after — run the same snippet under both eras and diff stdout, stderr, and exit codes to see what the rewrite actually changed.

## Install

Requires Python ≥ 3.10. No runtime dependencies beyond the standard library.

```bash
git clone https://github.com/joe10897/dep-time-machine
cd dep-time-machine
pip install -e .
```

> On Debian/Ubuntu system Python, use a venv (PEP 668 blocks global installs):
> `python3 -m venv .venv && .venv/bin/pip install -e .`

Or run without installing: `PYTHONPATH=src python -m deptime …`

If this saves you a debugging session, please star the repo — it helps other developers find it.

## Usage

**1. Write a snippet** — any Python file. It runs once per era, in that era's venv.

**2. Define eras** — a JSON or TOML file. Each era is a name plus pinned packages:

```json
{"eras": [{"name": "2021", "label": "pydantic v1", "packages": ["pydantic==1.10.13"]}, {"name": "2024", "label": "pydantic v2", "packages": ["pydantic==2.11.0"]}, {"name": "2026", "label": "pydantic v2.14", "packages": ["pydantic==2.14.4"]}]}
```

```toml
[[eras]]
name = "2021"
label = "pydantic v1"
packages = ["pydantic==1.10.13"]
```

**3. Run it:**

```bash
deptime run --snippet my_snippet.py --eras my_eras.json
```

### Options

| Flag | What it does |
| --- | --- |
| `--snippet PATH` | Python file to run in every era (required) |
| `--eras PATH` | Eras file, `.json` or `.toml` (required) |
| `--timeout SECONDS` | Max seconds per snippet run (default: 60) |
| `--install-timeout SECONDS` | Max seconds for `pip install` per era (default: 300) |
| `--report out.md` | Also write a Markdown report |
| `--json out.json` | Also write raw results (stdout/stderr/exit code/installed versions) as JSON |
| `-q / --quiet` | Summary table + diffs only |
| `--keep-venvs` | Keep the per-era venvs instead of deleting them (debugging) |

## What you get per era

- **stdout / stderr / exit code** of the snippet, captured separately
- **exact installed versions** (`pip list`), so a diff is traceable to a real version, not a pin that resolved differently
- **wall time**, plus timeout and install-failure reporting (a failed `pip install` is recorded, not fatal — the other eras still run)
- **unified diffs** of stdout and stderr between consecutive eras, and an `identical` note when nothing changed

## Why it's cool

- **Upgrade forensics** — pin down exactly which release changed a behaviour, error message, or return value before you bump a dependency.
- **Repro answers** — "works on my machine" becomes "here's the output under every version we ship."
- **Docs archaeology** — show, don't tell, how a library's API evolved.
- **Zero setup** — no Docker, no containers, no config beyond two small files.

## Project layout

```
dep-time-machine/
├── src/deptime/
│   ├── cli.py       # argparse CLI: `deptime run ...`
│   ├── runner.py    # per-era venvs, pip install, capture, installed versions
│   ├── diffing.py   # summary table, unified diffs, Markdown report
│   └── __main__.py  # `python -m deptime`
├── examples/
│   ├── demo.py      # pydantic v1 vs v2 vs v2.14 validation errors
│   ├── demo_api.py  # pydantic v1 vs v2 API renames (.dict() → .model_dump(), etc.)
│   ├── demo_settings.py  # BaseSettings: in pydantic v1, in pydantic-settings in v2
│   ├── demo_migration.py  # @validator/orm_mode (v1) vs @field_validator/from_attributes (v2)
│   ├── eras.json    # demo eras (JSON, 3 eras)
│   ├── eras.toml    # demo eras (TOML, 3 eras)
│   ├── eras_settings.json  # settings demo eras (adds pydantic-settings in v2)
│   ├── sample-report.md
│   ├── sample-report-api.md
│   ├── sample-report-settings.md
│   └── sample-report-migration.md
└── tests/test_smoke.py
```

## Roadmap

- [x] **3 eras** — the demo now runs 2021 / 2024 / 2026; pairwise diffs (every era vs every other) are still to do
- [ ] **Python-version eras** — run eras under different interpreters (e.g. 3.10 vs 3.12), not just different packages
- [ ] **Return-value capture** — structured comparison of a snippet's return value, not just printed output
- [ ] **HTML report** — a shareable side-by-side page with syntax highlighting
- [ ] **Caching** — reuse an era's venv across runs instead of rebuilding it
- [ ] **CI mode** — exit non-zero when behaviour drifts between eras, for regression gates
- [ ] **More demo eras** — `requests`, `click`, `numpy` behaviour changes across versions

## MVP scope

This is v0.1.0: three-era comparison over stdout/stderr/exit code, JSON + TOML era files, Markdown/JSON reports, stdlib only, no Docker. Python-version eras, HTML reports, and CI mode are deliberately out of scope for now.

## License

MIT — see [LICENSE](LICENSE).

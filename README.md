# dep-time-machine ⏳

[![Python >= 3.10](https://img.shields.io/badge/python-%3E%3D%203.10-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![PyPI](https://img.shields.io/pypi/v/dep-time-machine)](https://pypi.org/project/dep-time-machine/)
[![Version 0.6.0](https://img.shields.io/badge/version-0.6.0-green)](https://github.com/joe10897/dep-time-machine)

![dep-time-machine — same code, three dependency eras, behaviour diff](https://raw.githubusercontent.com/joe10897/dep-time-machine/main/assets/hero.svg)

**Run the same Python snippet under different dependency versions — and see exactly what changed.**

Ever upgraded a library and wondered *"did this used to behave differently?"* dep-time-machine answers that in seconds: it spins up an isolated venv per era, installs that era's pinned dependencies, runs your snippet in each one, and shows you a side-by-side diff of stdout, stderr, exit codes, and warnings.

No Docker. Stdlib only. One command.

> **Actually executed, not guessed.** Static tools can tell you an API was renamed. dep-time-machine runs your code under each version and proves what the behaviour change looks like — for any package you can pin, not just a curated list.

**Try it now, no install:**

```bash
uvx dep-time-machine run --snippet examples/demo.py --eras examples/eras.json
# or: pipx run dep-time-machine run --snippet examples/demo.py --eras examples/eras.json
```

New here? Star the repo, try a demo, and if you want to build with us, see [Contributing](#contributing--developers-welcome) — first-time contributors are very welcome.

## The 30-second demo

```bash
uvx dep-time-machine run --snippet examples/demo.py --eras examples/eras.json
```

The demo validates one bad input with pydantic — under pydantic v1 (2021), v2.11 (2024), and v2.14 (2026). Same code, same input. Different error messages:

```
Running examples/demo.py under 3 era(s): 2021 (pydantic v1), 2024 (pydantic v2), 2026 (pydantic v2.14)
# dep-time-machine results

## Summary

Era                   | Exit | Stdout  | Stderr  | Warnings | Time  | Installed
--------------------- | ---- | ------- | ------- | -------- | ----- | -----------------
2021 (pydantic v1)    | 0    | 4 lines | 0 lines | 0        | 0.1s  | pydantic==1.10.13
2024 (pydantic v2)    | 0    | 5 lines | 0 lines | 0        | 0.24s | pydantic==2.11.0
2026 (pydantic v2.14) | 0    | 5 lines | 0 lines | 0        | 0.25s | pydantic==2.14.4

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
dep-time-machine run --snippet examples/demo_api.py --eras examples/eras.json
```

`examples/demo_api.py` tries `.dict()` / `.model_dump()` / `.json()` / `.model_dump_json()` / `.schema()` / `.model_json_schema()` on the same model. In 2021, `model_dump()` and `model_dump_json()` are `AttributeError`; in 2024 and 2026 they work, while the old `.dict()` / `.json()` / `.schema()` calls still work but print deprecation warnings to stderr. Full output in [`examples/sample-report-api.md`](examples/sample-report-api.md).

### Third demo: BaseSettings moved out of pydantic

```bash
dep-time-machine run --snippet examples/demo_settings.py --eras examples/eras_settings.json
```

`examples/demo_settings.py` tries `from pydantic import BaseSettings` and `from pydantic_settings import BaseSettings`, then loads `APP_APP_NAME` / `APP_DEBUG` from the environment with whichever import works. In 2021, the pydantic import works and `pydantic-settings` isn't installed; in 2024 (pydantic 2.11.0 + pydantic-settings 2.5.2) and 2026 (pydantic 2.14.4 + pydantic-settings 2.13.0), the pydantic import raises `PydanticImportError` ("`BaseSettings` has been moved to the `pydantic-settings` package") while the `pydantic_settings` import works — and the env-var values (`from-env`, `True`) come through identically in all three eras. Full output in [`examples/sample-report-settings.md`](examples/sample-report-settings.md).

### Fourth demo: validators, config, and orm_mode

```bash
dep-time-machine run --snippet examples/demo_migration.py --eras examples/eras.json
```

`examples/demo_migration.py` tries the v1 style (`@validator`, `class Config` with `orm_mode = True`, `User.from_orm(...)`) and the v2 style (`@field_validator`, `model_config = ConfigDict(from_attributes=True)`, `User.model_validate(...)`) on the same model. In 2021 the v1 style works and the v2 style cannot even import `field_validator`. In 2024 and 2026 the v2 style works, while the v1 style warns on stderr (`@validator` deprecated, `orm_mode` renamed to `from_attributes`, `from_orm` deprecated) and then fails with `PydanticUserError: You must set the config attribute 'from_attributes=True' to use from_orm` — `orm_mode = True` alone no longer gets you there. Snippets run with `-W default`, so the class-based-config deprecation warning shows up in both v2 eras instead of being hidden by Python's default warning filters. Full output in [`examples/sample-report-migration.md`](examples/sample-report-migration.md).

Pairing note: a tool like `bump-pydantic` can rewrite v1 code to v2 style automatically; dep-time-machine is the check before and after — run the same snippet under both eras and diff stdout, stderr, and exit codes to see what the rewrite actually changed.

## Silent Drift: we measured 21 popular packages

Static API diffs tell you what signatures changed. They cannot tell you
what your code will *do* differently. So we measured behavior directly:
~210 deterministic probe checks executed under 2021 / 2024 / 2026 pins
of 31 popular packages (pydantic, requests, click, flask, httpx, django,
numpy, pandas, pytest, redis, openai, langchain-core, aiohttp, starlette,
uvicorn, cryptography, matplotlib, ...).

```mermaid
xychart-beta
    title "Silent Drift pilot: 31 packages, 2021 to 2026"
    x-axis ["Drifted", "Silent drift", "Fully stable"]
    y-axis "Packages" 0 --> 24
    bar [21, 16, 10]
```

```mermaid
xychart-beta
    title "Where the drift hides (packages)"
    x-axis ["Error messages", "Defaults & rendering", "Removed after warning", "Old release uninstallable"]
    y-axis "Packages" 0 --> 12
    bar [11, 10, 3, 10]
```

```mermaid
xychart-beta
    title "Drift rate by version bump (110 sampled pairs, 10 packages)"
    x-axis ["Major 2/17", "Minor 13/60", "Patch 0/33"]
    y-axis "Drift %" 0 --> 30
    bar [11.8, 21.7, 0]
```

| Metric | Value |
| --- | --- |
| Packages measured | 31 |
| Probe checks | ~210 |
| Drifted / silent | 21 / 16 |
| Localized drifts | 21 (11 documented, 8 vague, 2 undocumented, 0 warned) |
| Multi-version drift rate | 13.6% (patch 0%, minor 21.7%) |
| Static API prediction | Spearman rho 0.36-0.60 (weak) |

**21 of 31 packages drifted; 16 drifted silently** — no deprecation
warning preceded the change. Happy paths were uniformly stable; drift
concentrated in error messages, defaults and rendering: redis's pool
cap default went 2147483648 → 100, httpx flipped query-space encoding
twice, pandas changed its default string dtype, langchain-core's JSON
parser went from swallowing errors to raising, uvicorn's
`forwarded_allow_ips` default gained `::1`, matplotlib's default colour
cycle changed representation. We localized 21 drifts from the first
batch to the exact introducing version and checked changelogs: 11
documented, 8 vague, 2 absent — none warned.

Slide summary (6 pages): [`research/silent-drift-carousel.pdf`](research/silent-drift-carousel.pdf).
Full study, probes and per-package reports: [`research/`](research/)
(report: [`research/silent-drift-report.md`](research/silent-drift-report.md)).
Every row reproduces with one `uvx dep-time-machine run` command.

## Python-version eras

An era can pin the interpreter too — same packages, different Python:

```json
{"eras": [
  {"name": "py311", "python": "3.11", "packages": ["click==8.1.7"]},
  {"name": "py312", "python": "3.12", "packages": ["click==8.1.7"]}
]}
```

The interpreter is found on PATH (`python3.11`) or via uv
(`uv python install 3.11`); a missing interpreter fails that era with
a clear message, never silently substitutes the host Python.

## Bisect: which release broke it?

```bash
uvx dep-time-machine bisect --snippet probe.py --package click --from 8.1.7 --to 8.5.1
# bisecting click 8.1.7..8.5.1: 14 releases
#   8.3.1: same as 8.1.7
#   8.4.0: changed
# first changed release: click==8.4.0 (previous: 8.3.3)
```

Binary search over PyPI releases, venv-cached. Behaviour identity is
normalized stdout + exit code (`--include-stderr` to count stderr).

## Install

Requires Python ≥ 3.10. No runtime dependencies beyond the standard library.

```bash
uvx dep-time-machine --help          # zero-install, recommended
pipx install dep-time-machine        # persistent CLI
pip install dep-time-machine         # into your environment
```

From source (for contributors):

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
dep-time-machine run --snippet my_snippet.py --eras my_eras.json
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
| `--html out.html` | Also write a standalone HTML report (era cards, warnings, coloured diffs; single file, works offline) |
| `-q / --quiet` | Summary table, warnings and diffs only |
| `--normalize` | Normalize paths, addresses, timestamps and doc-link versions before diffing |
| `--fail-on-diff` | Exit 1 if behaviour drifts between eras (CI mode; combine with `--normalize`) |
| `--keep-venvs` | Keep the per-era venvs instead of deleting them (debugging) |
| `--no-cache` | Do not reuse cached era venvs |
| `--jobs N` | Run eras in parallel |
| `--capture-result` | Also diff a `RESULT` variable defined by the snippet |
| `--cache-dir PATH` | Cached era venvs directory (default `~/.cache/dep-time-machine/venvs`, or `$DEPTIME_CACHE_DIR`) |

## What you get per era

- **stdout / stderr / exit code** of the snippet, captured separately
- **exact installed versions** (`pip list`), so a diff is traceable to a real version, not a pin that resolved differently
- **wall time**, plus timeout and install-failure reporting (a failed `pip install` is recorded, not fatal — the other eras still run)
- **unified diffs** of stdout and stderr between consecutive eras, and an `identical` note when nothing changed
- **warnings summary** — deprecation and other warnings parsed out of stderr, counted per era, with what appeared or disappeared between eras (snippets run with `-W default`, so library-internal warnings are not hidden)
- **Venv cache** — era venvs are cached by interpreter + exact pins, so repeat runs skip venv creation and pip install (measured 16.9s → 0.34s on the click demo); `--no-cache` opts out
- **HTML report** — `--html report.html` writes one self-contained page: a drift verdict banner, era cards (exit code, warnings, versions), new/gone warning badges, and coloured diffs. Attach it to a PR or CI artifacts; see [`examples/sample-report-migration.html`](examples/sample-report-migration.html)
- **CI mode** — `--fail-on-diff` exits non-zero when stdout, stderr, or exit code drift between eras; add `--normalize` so paths and doc-link versions do not count as drift

## Why it's cool

- **Upgrade forensics** — pin down exactly which release changed a behaviour, error message, or return value before you bump a dependency.
- **Repro answers** — "works on my machine" becomes "here's the output under every version we ship."
- **Docs archaeology** — show, don't tell, how a library's API evolved.
- **Zero setup** — no Docker, no containers, no config beyond two small files.

## Project layout

```
dep-time-machine/
├── src/deptime/
│   ├── cli.py       # argparse CLI: `dep-time-machine run ...`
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
- [x] **HTML report** — `--html` writes a shareable single-file page with era cards and coloured diffs
- [x] **Caching** — era venvs cached by interpreter + pins; repeat runs are ~50x faster
- [x] **CI mode** — `--fail-on-diff` exits non-zero when behaviour drifts between eras, for regression gates
- [x] **Warnings summary** — warnings parsed from stderr, counted per era, with new/gone tracking between eras
- [ ] **More demo eras** — `requests`, `click`, `numpy` behaviour changes across versions

## MVP scope

This is v0.6.0: three-era comparison over stdout/stderr/exit code, warnings summary, diff normalization, CI mode (`--fail-on-diff`), JSON + TOML era files, Markdown/JSON/HTML reports, venv caching, stdlib only, no Docker. Python-version eras are deliberately out of scope for now.

## For coding agents

This repo ships an Agent Skill at [`skills/dep-time-machine/SKILL.md`](skills/dep-time-machine/SKILL.md). Point your coding agent at it and it will know when to verify a dependency upgrade by actually running the same snippet under the old and new versions, how to write the eras file, and how to read the warnings summary and diff.

## Contributing — developers welcome

dep-time-machine is open source (MIT) and built in the open. **Developers of every level are welcome** — whether it's your first pull request or your hundredth.

Good places to start:

- **New demo eras** — `requests`, `click`, `numpy`, `sqlalchemy`… a small snippet plus an eras file is a complete contribution
- **Venv caching + parallel eras** — the biggest speed win left on the roadmap
- **Python-version eras** — run eras under different interpreters, not just different packages
- **Return-value capture, pairwise diffs**
- **Docs, translations, and bug reports** — a clear reproduction snippet is gold here

See [CONTRIBUTING.md](CONTRIBUTING.md) for setup (two commands), how to run the tests, and what a good PR looks like. Not sure where to begin? Open an issue and say hello — we'll find you a first task together.

If this project is useful to you, a star helps other developers find it. If you build something with it, tell us in an issue — we love seeing real upgrade stories.

## License

MIT — see [LICENSE](LICENSE).

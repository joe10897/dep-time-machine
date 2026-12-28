# Research: behavioral drift across Python package versions

This directory holds the replication material for an empirical study of
**behavioral drift** — interface unchanged, runtime behaviour changed —
measured by actually executing probe snippets under pinned versions from
different eras with [dep-time-machine](https://pypi.org/project/dep-time-machine/).

Static API studies (e.g. PyPI API Drift, 2026) measure which names exist
in which release. They cannot see behaviour. Prior work reports only
~27.7% of behavioral incompatibilities are documented. This study asks:
how often does behaviour drift, how much of it is silent (no warning, no
changelog), and how much lands in patch/minor releases?

## Layout

- `probes/` — deterministic, offline probe snippets per package, plus
  the eras files that pin the versions compared.
- `pilot-*.md` — generated reports from pilot runs.

## Pilot results (2026-12-27 to 2026-12-29, 31 packages)

Eras are 2021 / 2024 / 2026 pins unless noted. "Silent" = no deprecation
warning in the earlier era preceded the change. Full per-package reports
in `pilot-<pkg>.md`; exact-version localization in
`drift-localization.md`; write-up in `silent-drift-report.md`.

| Package | Eras | Drift | Silent? |
| --- | --- | --- | --- |
| pydantic | 1.10.13 → 2.11.0 → 2.14.4 | validation messages, `from_orm` removed, settings moved | partly warned |
| requests | 2.26.0 → 2.32.3 → 2.34.2 | none | — |
| click | 8.0.3 → 8.1.7 → 8.5.1 | unknown-option error gained quotes (8.4.0, unchangelogged) | silent |
| flask | 2.0.2 → 3.0.3 → 3.1.3 | redirect `Location` absolute → relative (werkzeug 2.1) | silent |
| httpx | 0.21.1 → 0.27.2 → 0.29.0 | query space encoding `+` → `%20` (0.24) → `+` (0.28) | silent |
| rich | 10.16.1 → 13.9.4 → 15.0.0 | none | — |
| typer | 0.4.0 → 0.15.1 → 0.30.1 | help/error rendering, type names, wording | silent |
| sqlalchemy | 1.4.29 → 2.0.36 → 2.1.10 | none | — |
| pytest | 6.2.5 → 8.3.4 → 9.2.0 | `raises` mismatch message reformatted (7.2, 9.0) | silent |
| urllib3 | 1.26.7 → 2.3.0 → 2.8.1 | URL parse error message | silent |
| pyyaml | 6.0 → 6.0.2 → 6.0.5 | 2021 uninstallable on Python 3.12; else none | installability |
| numpy | 1.26.0* → 2.1.3 → 2.5.5 | NEP 50 overflow, scalar repr, ndim>0 removal | partly warned |
| pandas | 2.1.3* → 2.2.3 → 3.1.2 | string dtype `object` → `str`; warned removals | dtype silent |
| django | 4.0 → 5.1.4 → 6.1.4 | none | — |
| fastapi | 0.70.1 → 0.115.6 → 0.168.5 | 422 error shape (inherited pydantic v1→v2) | inherited |
| redis | 4.1.0 → 5.2.1 → 8.2.1 | pool cap default 2147483648 → 100 | silent |
| boto3 | 1.20.26 → 1.35.90 → 1.45.8 | none | — |
| openai | 0.11.5 → 1.58.1 → 3.76.1 | missing-key message, `model_dump` fields | silent |
| langchain-core | 0.1.4† → 0.3.28 → 1.9.6 | JSON parser: swallow error → raise | silent |
| celery | 5.2.3 → 5.4.0 → 5.7.0 | none 2024→2026; 2021 crashes on Python 3.12 | installability |
| pillow | 10.0.0* → 11.0.0 → 13.0.0 | default font bitmap → FreeType, text metrics | silent |
| aiohttp | 3.9.0* → 3.11.11 → 3.14.5 | none | — |
| starlette | 0.17.1 → 0.45.1 → 1.11.2 | `NoMatchFound` gained a message; `HTTP_422_*` constant renamed | partly warned |
| uvicorn | 0.16.0 → 0.34.0 → 0.58.0 | `forwarded_allow_ips` default gained `::1` | silent |
| cryptography | 36.0.1 → 44.0.0 → 51.0.1 | Fernet bad-key / PEM load errors reformatted; legacy ciphers decrepit-warned | partly warned |
| jinja2 | 3.0.3 → 3.1.5 → 3.1.6‡ | none | — |
| marshmallow | 3.15.0§ → 3.23.2 → 4.4.0 | none within probe (see confound note) | installability |
| attrs | 21.4.0 → 24.3.0 → 26.1.0 | validator error repr gained `alias=`; `FrozenInstanceError` gained a message | silent |
| orjson | 3.9.3* → 3.10.13 → 3.13.0 | `loads` error message gained "expected a string key" | silent |
| psycopg | 3.1.12* → 3.2.3 → 3.3.11 | `Identifier.as_string(None)`: `ValueError` → quoted identifier | silent |
| matplotlib | 3.7.3* → 3.10.0 → 3.11.2 | `prop_cycle` hex → RGB tuples; text extent / rendered colours changed | silent |

\* earliest release installable on Python 3.12. † first release year 2023.
‡ latest release (2025); no 2026 release exists. § earliest release that
runs on Python 3.12 (2021's 3.14.1 crashes importing `distutils`).

Expansion confounds (2026-12-29 batch): jinja2's 2021 era needs an
era-appropriate `markupsafe==2.0.1` pin; psycopg is probed via the
`psycopg[binary]` extra (no system libpq); old marshmallow load-result
dict ordering is hash-seed nondeterministic, so the probe sorts dicts
(ordering drift is therefore not measured); matplotlib stderr carries
transitive pyparsing/numpy deprecation warnings that are not counted
as matplotlib drift, and numpy scalar-repr drift is converted away
with `float()` since numpy is already counted separately.

**Headline: 21 of 31 packages drifted; 16 drifted silently** (4 more partly warned, 1 inherited).

```mermaid
xychart-beta
    title "Silent Drift pilot: 31 packages, 2021 to 2026"
    x-axis ["Drifted", "Silent drift", "Fully stable"]
    y-axis "Packages" 0 --> 24
    bar [21, 16, 10]
```

```mermaid
xychart-beta
    title "Where the drift hides (packages, overlapping)"
    x-axis ["Error messages", "Defaults & rendering", "Removal", "2021 pin substituted/crashed"]
    y-axis "Packages" 0 --> 12
    bar [11, 10, 3, 10]
```

 Happy
paths are stable; drift hides in error messages, defaults and
rendering. Silent is not the same as undocumented: of 6 localized
drifts, 4 were in changelogs, 1 vaguely, 1 (click 8.4.0) not at all —
but none had a deprecation warning. All localized drifts landed in
minor/major releases, none in patch releases.

Method notes:

- Probes must not print the package version — trivial drift drowns signal.
- `--normalize` is required so paths/doc-link versions do not count.
- Era-appropriate transitive pins are sometimes required (flask 2.0
  needs werkzeug 2.0; typer needs matching click) — a transitive
  mismatch is an artifact, not drift; pin it away and document it.
  Drift can also be *inherited* through a dependency (fastapi's 422
  shape is pydantic's) or *attributed* to one (flask's redirect is
  werkzeug's).
- Old releases may be uninstallable or crash on a modern interpreter;
  that is an installability finding, recorded separately.
- Interpreter-interaction warnings and host-env contamination (proxy
  variables breaking old httpx) are confounds to flag, not drift.

## Contributing a probe

Pick a package, write 5–10 deterministic offline probes covering core
APIs and error paths, add an eras file with 2021 / 2024 / current pins,
and open a PR. Probes that print versions, timestamps, or anything
network-dependent will be asked to change.

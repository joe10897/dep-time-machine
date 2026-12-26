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

## Pilot results (2026-12-27, 13 packages)

Eras are 2021 / 2024 / 2026 pins unless noted. "Silent" = no deprecation
warning in the earlier era preceded the change.

| Package | Eras | Drift | Silent? |
| --- | --- | --- | --- |
| pydantic | 1.10.13 → 2.11.0 → 2.14.4 | validation messages, `from_orm` removed, settings moved | partly warned |
| requests | 2.26.0 → 2.32.3 → 2.34.2 | none | — |
| click | 8.0.3 → 8.1.7 → 8.5.1 | unknown-option error gained quotes | silent |
| flask | 2.0.2 → 3.0.3 → 3.1.3 | redirect `Location` absolute → relative | silent |
| httpx | 0.21.1 → 0.27.2 → 0.29.0 | query space encoding `+` → `%20` → `+` (flipped twice) | silent |
| rich | 10.16.1 → 13.9.4 → 15.0.0 | none | — |
| typer | 0.4.0 → 0.15.1 → 0.30.1 | help/error rendering, type names, error wording | silent |
| sqlalchemy | 1.4.29 → 2.0.36 → 2.1.10 | none (one interpreter-interaction warning) | — |
| pytest | 6.2.5 → 8.3.4 → 9.2.0 | `raises` mismatch message reformatted twice | silent |
| urllib3 | 1.26.7 → 2.3.0 → 2.8.1 | URL parse error message | silent |
| pyyaml | 6.0 → 6.0.2 → 6.0.5 | 2021 era uninstallable on Python 3.12; 2024→2026 none | installability |
| numpy | 1.26.0* → 2.1.3 → 2.5.5 | NEP 50 overflow error, scalar repr, ndim>0 conversion removed | partly warned |
| pandas | 2.1.3* → 2.2.3 → 3.1.2 | string dtype `object` → `str`; `applymap`/`M` removed after warnings | dtype silent |

\* numpy/pandas 2021 releases have no cp312 wheels; earliest installable
on Python 3.12 used instead.

Headline pattern: **happy paths are stable; drift hides in error
messages and defaults, and most of it is silent.** 9 of 13 packages
drifted; only pandas/numpy removals were consistently preceded by
deprecation warnings.

Method notes:

- Probes must not print the package version — trivial drift drowns signal.
- `--normalize` is required so paths/doc-link versions do not count.
- Era-appropriate transitive pins are sometimes required (flask 2.0 needs
  werkzeug 2.0; typer needs matching click) — a transitive mismatch is
  an artifact, not drift, and must be pinned away and documented.
- Old releases may be uninstallable on a modern interpreter; that is an
  installability finding, recorded separately from behaviour drift.
- Interpreter-interaction warnings (old library code calling APIs the
  host Python deprecated) are a confound to flag, not library drift.

## Contributing a probe

Pick a package, write 5–10 deterministic offline probes covering core
APIs and error paths, add an eras file with 2021 / 2024 / current pins,
and open a PR. Probes that print versions, timestamps, or anything
network-dependent will be asked to change.

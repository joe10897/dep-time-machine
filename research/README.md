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

## Pilot results (2026-12-27)

| Package | Eras | Probes | Drift found |
| --- | --- | --- | --- |
| requests | 2.26.0 → 2.32.3 → 2.34.2 | 6 | None — identical stdout/stderr across all eras |
| click | 8.0.3 → 8.1.7 → 8.5.1 | 5 | 1 silent drift: unknown-option error message gained quotes (`No such option: --nope` → `No such option '--nope'.`) between 8.1 and 8.5, with no warning |

Method notes from the pilot:

- Probes must not print the package version — that is trivial drift and
  drowns the signal.
- `--normalize` is required so paths and doc-link versions do not count.
- Error paths are where drift hides: help text and happy paths were
  stable in both pilots; the one drift found was in an error message.

## Contributing a probe

Pick a package, write 5–10 deterministic offline probes covering core
APIs and error paths, add an eras file with 2021 / 2024 / current pins,
and open a PR. Probes that print versions, timestamps, or anything
network-dependent will be asked to change.

# Multi-version drift measurement (10 packages × 12 versions)

Measured 2026-12-29 with dep-time-machine on Python 3.12. Each package's
existing probe (`probes/<pkg>_probe.py`) was run under 12 versions
spanning 2021–2026, selected evenly by release date from the PyPI JSON
API (stable releases only, backports excluded, patch releases included
where the spacing landed on them). Era files:
`probes/eras_<pkg>_multi.json`; full per-package reports:
`multi-<pkg>.md`. Runs used `--normalize` and the default venv cache.

**Drift** below means normalized stdout or exit code changed between
consecutive sampled versions. Stderr-only changes are reported
separately: in this dataset every stderr-only change was a
host-interpreter deprecation warning (old library code calling APIs
Python 3.12 deprecates) whose line numbers moved — an interpreter
confound, not library behaviour. Two sampled versions crashed at
import on Python 3.12 (urllib3 1.26.3, redis 4.0.0); pairs touching
them are installability findings, excluded from behavioural counts.
One typer pair (0.15.2 → 0.16.1) changed only because the era click
pin changed (8.1.7 → 8.5.1, whose unknown-option message gained
quotes); excluded as a transitive-pin artifact.

## Headline

- **110 consecutive version pairs; 15 with behavioural drift (13.6%).**
- **By bump type: major 2/17 (11.8%), minor 13/60 (21.7%),
  patch 0/33 (0%).** No patch pair drifted behaviourally in this
  sample — consistent with the localization study, now with a
  denominator. (0.x packages counted by semver position: a 0.27 →
  0.28 step is "minor".)
- Raw drift including stderr: 25/110 pairs; the 7 extra stderr-only
  pairs are all interpreter-warning line-number churn (flask ×4,
  pytest ×2, httpx ×1), plus the 2 crash pairs and 1 pin artifact
  above account for the rest of the gap between 25 and 15.
- requests and rich: zero drift across all 12 versions each.

## Per package

| Package | Versions | Pairs | Behavioural drift | Rate | Drift pairs (bump) |
| --- | --- | ---: | ---: | ---: | --- |
| click | 8.0.0 → 8.5.1 | 11 | 1 | 9% | 8.3.1→8.4.0 (minor) |
| httpx | 0.17.0 → 0.29.0 | 11 | 3 | 27% | 0.19.0→0.22.0, 0.23.1→0.24.0, 0.27.2→0.28.0 (minor) |
| pytest | 6.2.2 → 9.2.0 | 11 | 2 | 18% | 7.1.3→7.2.2 (minor), 8.3.5→9.0.0 (major) |
| flask | 2.0.0 → 3.1.3 | 11 | 1 | 9% | 2.0.2→2.1.0 (minor) |
| requests | 2.26.0 → 2.34.2 | 11 | 0 | 0% | — |
| rich | 9.6.2 → 15.0.0 | 11 | 0 | 0% | — |
| urllib3 | 1.26.3 → 2.8.1 | 11 | 1 | 9% | 2.7.0→2.8.1 (minor) |
| typer | 0.4.0 → 0.30.3 | 11 | 3 | 27% | 0.9.1→0.12.4, 0.21.1→0.26.8, 0.26.8→0.30.3 (minor) |
| redis | 4.0.0 → 8.2.1 | 11 | 2 | 18% | 5.0.8→5.2.1 (minor), 7.1.1→8.0.1 (major) |
| pillow | 10.0.0 → 13.0.0 | 11 | 2 | 18% | 10.0.0→10.1.0, 11.2.1→11.3.0 (minor) |
| **Total** | | **110** | **15** | **13.6%** | |

Note sampled pairs are not adjacent releases: a "pair" spans whatever
releases lie between the two sampled versions, so per-pair rates are
an upper bound on per-release rates, and a drift pair localizes the
change only to that interval (exact versions for click/httpx/pytest/
flask are in `drift-localization.md`).

## What drifted

- **click** 8.4.0: unknown-option error gained quotes.
- **httpx**: `raise_for_status` message reworded (by 0.22.0); query
  space encoding `+` → `%20` (0.24.0) → `+` (0.28.0).
- **pytest**: `raises` mismatch message reformatted (7.2, 9.0);
  private fixture-scope attribute gone by 9.0.
- **flask** 2.1.0 (werkzeug): redirect `Location` absolute → relative.
- **urllib3** 2.8.1: URL parse error message reworded.
- **typer**: plain click help/errors → Rich panels (by 0.12.4);
  unknown-option suggestion format (by 0.26.8); bad-value message and
  help type names (by 0.30.3).
- **redis**: pipeline GET stack gained `keys` option (by 5.2.1);
  connection-pool cap default 2147483648 → 100 (by 8.0.1).
- **pillow**: default font bitmap → FreeType, text metrics changed
  (10.1.0); AVIF extension support added (11.3.0).

## Method notes

- Version selection: PyPI JSON API, stable releases from 2021 on,
  backports (version lower than a previous release) dropped, 12
  versions nearest to evenly spaced target dates. Pillow restricted
  to releases with cp312 manylinux x86_64 wheels, so its span starts
  at 10.0.0 (2023), not 2021.
- Transitive pins: flask eras pin `werkzeug>=M.m,<M.(m+1)` matching
  the flask minor; typer eras pin click 8.0.3 (typer 0.4.x) and
  8.1.7 (typer 0.6–0.15), unpinned from 0.16.1 (typer ≥0.26 no
  longer depends on click). All other dependencies resolved at
  install time, as in the pilot — so a drift can in principle be
  inherited from a dependency whose resolved version changed between
  eras; installed versions are recorded in each `multi-<pkg>.md`.
- Install failures: none — all 120 era venvs installed. Two probes
  crashed at import on Python 3.12 (urllib3 1.26.3:
  `urllib3.packages.six.moves` gone; redis 4.0.0: `distutils`
  removed), recorded as installability findings.
- `--normalize` does not strip warning line numbers, which is why
  stderr-only churn appears in raw counts; behavioural drift is
  therefore defined on stdout/exit code, with stderr reported
  separately.
- Probe coverage is partial (5–8 probes per package); all rates are
  lower bounds within that coverage.

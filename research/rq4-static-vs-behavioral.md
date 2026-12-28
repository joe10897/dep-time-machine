# RQ4: Does static public-API change predict behavioral drift?

*Silent Drift study, 2026-12-29. Companion to `silent-drift-report.md`;
pilot data in `README.md` (21 packages, eras 2021/2024/2026).*

## Headline

Static API change is a **weak-to-moderate, noisy predictor** of the
behavioral drift our probes observed — useful as a risk signal, useless
as a substitute for execution. Two independent static measures agree on
the shape of the answer:

- **Top-level surface** (our measurement, all 40 measurable era pairs):
  Spearman ρ = **0.36** between name churn (added + removed) and
  behavioral drift. Predicting drift from "any name removed" gives
  precision 0.78 / recall 0.61.
- **Full public-API surface** (PyPI API Drift dataset, 17 covered era
  pairs): Spearman ρ = **0.60** for breaking-symbol count, 0.63 for
  total churn. Median breaking symbols: 159 in drifting pairs vs 11.5
  in non-drifting pairs.

The failures are the finding. Behavioral drift occurred with **zero**
top-level API change (urllib3 2024→2026 error-message change; pillow
2024→2026 AVIF support), and large static churn occurred with **no**
observed behavioral drift (sqlalchemy 1.4→2.0: +132/−7 top-level names,
probes identical; pandas 2.1→2.2: 418 breaking symbols in the static
dataset, probe stdout identical). Static diffs measure what *exists*;
the drift that bites — messages, defaults, encoding, parser semantics —
mostly lives where the surface does not move.

## Method

**Behavioral drift (dependent variable).** Per era pair, from the pilot
reports (`pilot-<pkg>.md`): probe stdout/stderr changed between
consecutive eras, excluding interpreter-interaction warnings (old
library code on modern Python), as in the pilot README. 40 of 42 pairs
measurable (pyyaml 2021 uninstallable, celery 2021 crashes); 23 drifted,
17 did not. Pandas 2021→2024 counts as no drift (stdout identical; a new
FutureWarning is a warning, not yet a behavior change).

**Static measure A — top-level surface (ours).** For each era, import the
top-level module inside the era's cached dep-time-machine venv and record
public names (`dir()` minus `_`-private). Diff consecutive eras.
Script: `static_api_diff.py`; raw output: `rq4-static-api-diff.json`.
This is deliberately the cheap measure a practitioner would compute —
and it is shallow: submodule APIs (django, pillow, langchain-core expose
1–4 top-level names) are invisible to it.

**Static measure B — full surface (PyPI API Drift).** The dataset is
publicly downloadable (Hugging Face `pushkar87dg/pypi-api-drift`, data
CC BY 4.0; 1,872 libraries, up to 80 recent releases each, 2021–Oct
2026). We downloaded `data/releases.parquet` (and verified
`data/changes.parquet`, 15.3M rows) and summed per-release
`n_added` / `n_removed` / `n_breaking_symbols` over each era interval.
Coverage is partial: the 80-release cap and Oct-2026 cutoff exclude many
of our era endpoints (fastapi, boto3, openai, langchain-core, django
entirely; most 2026 pins), leaving **17 covered pairs**. Numbers below
are sums over the interval, so they scale with release count.

## Results A: top-level surface, 40 era pairs

| Package | Pair | +added | −removed | Behavioral drift |
| --- | --- | ---: | ---: | --- |
| pydantic | 2021→2024 | 81 | 141 | yes |
| pydantic | 2024→2026 | 4 | 0 | yes |
| requests | 2021→2024 | 1 | 0 | no |
| requests | 2024→2026 | 1 | 0 | no |
| click | 2021→2024 | 0 | 2 | no |
| click | 2024→2026 | 5 | 5 | yes |
| flask | 2021→2024 | 5 | 5 | yes |
| flask | 2024→2026 | 0 | 0 | no |
| httpx | 2021→2024 | 1 | 0 | yes |
| httpx | 2024→2026 | 1 | 0 | yes |
| rich | 2021→2024 | 1 | 0 | no |
| rich | 2024→2026 | 0 | 0 | no |
| typer | 2021→2024 | 1 | 0 | yes |
| typer | 2024→2026 | 2 | 7 | yes |
| sqlalchemy | 2021→2024 | 132 | 7 | no |
| sqlalchemy | 2024→2026 | 19 | 2 | no |
| pytest | 2021→2024 | 27 | 2 | yes |
| pytest | 2024→2026 | 13 | 2 | yes |
| urllib3 | 2021→2024 | 7 | 4 | no |
| urllib3 | 2024→2026 | 0 | 0 | **yes** |
| pyyaml | 2024→2026 | 0 | 0 | no |
| numpy | 2021→2024 | 33 | 92 | yes |
| numpy | 2024→2026 | 2 | 3 | yes |
| pandas | 2021→2024 | 0 | 0 | no |
| pandas | 2024→2026 | 3 | 2 | yes |
| django | 2021→2024 | 0 | 0 | no |
| django | 2024→2026 | 0 | 0 | no |
| fastapi | 2021→2024 | 1 | 0 | yes |
| fastapi | 2024→2026 | 3 | 0 | no |
| redis | 2021→2024 | 8 | 1 | yes |
| redis | 2024→2026 | 28 | 1 | yes |
| boto3 | 2021→2024 | 0 | 0 | no |
| boto3 | 2024→2026 | 0 | 0 | no |
| openai | 2021→2024 | 80 | 21 | yes |
| openai | 2024→2026 | 42 | 1 | yes |
| langchain-core | 2023→2024 | 2 | 0 | yes |
| langchain-core | 2024→2026 | 2 | 1 | yes |
| celery | 2024→2026 | 0 | 0 | no |
| pillow | 2021→2024 | 1 | 0 | yes |
| pillow | 2024→2026 | 0 | 0 | **yes** |

(pyyaml 2021→2024 and celery 2021→2024 excluded: era not measurable.)

- Median churn: **5** names in drifting pairs, **0** in non-drifting.
- Spearman ρ(churn, drift) = **0.36**; ρ(removed, drift) = 0.37.
- Predict drift iff any name removed: TP14 FP4 FN9 TN13 —
  precision **0.78**, recall **0.61**. Nine drifting pairs removed
  nothing at top level (httpx both pairs, typer 2021→2024, fastapi,
  langchain-core, pillow, pydantic 2024→2026, urllib3 2024→2026).
- Predict drift iff any churn: precision 0.72, recall 0.91 — but 8 of
  17 stable pairs also churn, and 2 drifting pairs have zero churn.

## Results B: full surface (PyPI API Drift), 17 covered pairs

| Package | Interval | Releases | Breaking symbols | Behavioral drift |
| --- | --- | ---: | ---: | --- |
| pydantic | 1.10.13→2.11.0 | 53 | 1165 | yes |
| requests | 2.26.0→2.32.3 | 10 | 2 | no |
| requests | 2.32.3→2.34.2 | 7 | 0 | no |
| click | 8.0.3→8.1.7 | 9 | 20 | no |
| flask | 2.0.2→3.0.3 | 19 | 149 | yes |
| flask | 3.0.3→3.1.3 | 4 | 3 | no |
| httpx | 0.21.1→0.27.2 | 16 | 7 | yes |
| rich | 10.16.1→13.9.4 | 43 | 33 | no |
| rich | 13.9.4→15.0.0 | 9 | 2 | no |
| typer | 0.4.0→0.15.1 | 26 | 408 | yes |
| pytest | 6.2.5→8.3.4 | 30 | 87 | yes |
| urllib3 | 1.26.7→2.3.0 | 25 | 288 | **no** |
| numpy | 1.26.0→2.1.3 | 11 | 1462 | yes |
| pandas | 2.1.3→2.2.3 | 5 | 418 | **no** |
| redis | 4.1.0→5.2.1 | 39 | 546 | yes |
| pillow | 10.0.0→11.0.0 | 6 | 159 | yes |
| pillow | 11.0.0→13.0.0 | 9 | 31 | yes |

- Spearman ρ(breaking symbols, drift) = **0.60**; ρ(total churn) = 0.63.
- Median breaking symbols: **159** (drift) vs **11.5** (no drift).
- Counterexamples both ways: pandas (418 breaking, no probe drift) and
  urllib3 (288, no probe drift) vs httpx (7 breaking, encoding flipped)
  and pillow 11→13 (31, default-font metrics changed).

## Interpretation

Static churn and behavioral drift share a cause — major-version
rewrites (pydantic, numpy, openai) move both — which is why the
correlation is positive. But they measure different things, and the
residual is exactly the Silent Drift phenomenon: message, default,
encoding and rendering changes that leave the symbol table untouched,
plus surface growth (sqlalchemy's +132 names, redis's generated
commands) that changes nothing a probe can observe. A static gate
("no removals, safe to upgrade") would have waved through 9 of 23
drifting era pairs at top level; even the full-surface measure cannot
see httpx's encoding flip coming. Conversely, blocking on static churn
alone blocks stable upgrades (sqlalchemy, pandas 2.1→2.2).

Practical reading: use static diffs to *prioritize* which upgrades to
probe, and execution to *decide*. That is the dep-time-machine workflow.

## Limitations

- **Probe coverage** bounds the dependent variable: "no drift" means no
  drift *in our probes*, so false negatives (pandas, urllib3) may be
  probe gaps rather than true stability. This biases ρ downward.
- **Top-level surface is shallow** for submodule-heavy packages
  (django 4 names, pillow 1–2, langchain-core 1–4); measure A
  understates their static change. Measure B fixes depth but covers
  only 17/40 pairs, biased toward slower-releasing packages.
- **Interval sums** in measure B scale with release count and interval
  length; we did not normalize per release or per year.
- **Small n**: 40 and 17 pairs; ρ estimates are indicative, not precise.
  No significance claim is made.
- Era pairs are not independent (two pairs share a package and a middle
  era).
- Behavioral drift is binary here; magnitude (one message vs a rewrite)
  is not weighted.

## Reproducibility

```bash
PYTHONPATH=src python3 research/static_api_diff.py   # measure A
```

Measure B: download `data/releases.parquet` from
https://huggingface.co/datasets/pushkar87dg/pypi-api-drift (CC BY 4.0)
and sum `n_breaking_symbols` over each era interval by
`version_index`. Dataset: PyPI API Drift (Gopalakrishna, 2026),
https://pypi.org/project/pypi-api-drift/

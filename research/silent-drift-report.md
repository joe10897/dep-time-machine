# Silent Drift: An Empirical Study of Behavioral Changes Across Python Package Versions

*Technical report draft — data collection in progress (pilot: 21 packages, 2026-12-27)*

## Abstract

Static API-diff tools tell you what signatures changed between package
versions. They cannot tell you what your code will *do* differently.
We measure behavioral drift directly: for each package we execute the
same deterministic probe snippet under pinned versions from 2021, 2024
and 2026 in isolated environments, and diff stdout, stderr, exit code
and warnings. In a 21-package pilot (~140 probes), 14 packages drifted
and 11 drifted *silently* — no deprecation warning in the earlier era
preceded the change. Happy paths were uniformly stable; drift
concentrated in error messages and defaults. All probes, era
definitions and reports are open and reproducible with one command.

## 1. Introduction

Dependency upgrades break code in two ways. Interface breaks (removed
or renamed APIs) are visible to static analysis and increasingly well
measured. Behavioral breaks — same interface, different runtime
behavior — are not: an error message reworded, a default flipped, an
encoding changed. Mostafa et al. found only ~27.7% of behavioral breaking changes in
Java libraries were documented; whether Python differs is part of
what we measure. Tests that assert on messages,
snapshots that capture rendering, and clients that parse headers all
sit downstream of these changes.

This study asks, with execution as the instrument:

- **RQ1.** How often does observable behavior drift between versions of
  popular packages, within probe coverage?
- **RQ2.** What fraction of drift is silent (no prior deprecation
  warning, and — work in progress — no changelog entry)?
- **RQ3.** Where does drift concentrate: happy paths, error paths,
  defaults, rendering?
- **RQ4.** Does static API change predict behavioral drift?

## 2. Method

**Instrument.** dep-time-machine (open source, PyPI): per era, a fresh
venv, pinned installs, snippet execution with `-W default` (surfacing
library-internal deprecation warnings), capture of stdout/stderr/exit
code/installed versions, consecutive-era unified diffs with
normalization of paths, addresses, timestamps and doc-link versions.
Era venvs are cached by interpreter + pins, making re-runs ~50x faster
(measured 16.9s → 0.34s), which is what makes batch measurement
practical.

**Probes.** Per package, 5–8 deterministic offline probes covering
core APIs and error paths, derived from documented behavior. Probes
never print the package version (trivial drift). Era-appropriate
transitive pins are applied where a bare pin no longer imports
(e.g. flask 2.0 requires werkzeug 2.0), and documented.

**Eras.** 2021 / 2024 / 2026 pins (2026 = latest at measurement).
Where a 2021 release has no wheel for the host interpreter
(numpy/pandas on Python 3.12), the earliest installable release is
used and flagged. A release that cannot install at all is recorded as
an installability finding, separate from behavior drift.

**Silent.** A drift is silent if the earlier era emitted no
deprecation warning for that path. Changelog documentation is being
checked per localized drift (Section 4.3).

## 3. Pilot results (21 packages)

| Package | Eras | Drift | Silent? |
| --- | --- | --- | --- |
| pydantic | 1.10.13 → 2.11.0 → 2.14.4 | validation messages, `from_orm` removed, settings moved | partly warned |
| requests | 2.26.0 → 2.32.3 → 2.34.2 | none | — |
| click | 8.0.3 → 8.1.7 → 8.5.1 | unknown-option error gained quotes | silent |
| flask | 2.0.2 → 3.0.3 → 3.1.3 | redirect `Location` absolute → relative | silent |
| httpx | 0.21.1 → 0.27.2 → 0.29.0 | query space encoding `+` → `%20` → `+` | silent |
| rich | 10.16.1 → 13.9.4 → 15.0.0 | none | — |
| typer | 0.4.0 → 0.15.1 → 0.30.1 | help/error rendering, type names, wording | silent |
| sqlalchemy | 1.4.29 → 2.0.36 → 2.1.10 | none | — |
| pytest | 6.2.5 → 8.3.4 → 9.2.0 | `raises` mismatch message reformatted twice | silent |
| urllib3 | 1.26.7 → 2.3.0 → 2.8.1 | URL parse error message | silent |
| pyyaml | 6.0 → 6.0.2 → 6.0.5 | 2021 uninstallable on Python 3.12; else none | installability |
| numpy | 1.26.0* → 2.1.3 → 2.5.5 | NEP 50 overflow, scalar repr, ndim>0 removal | partly warned |
| pandas | 2.1.3* → 2.2.3 → 3.1.2 | string dtype `object` → `str`; warned removals | dtype silent |

```mermaid
xychart-beta
    title "Silent Drift pilot: 21 packages, 2021 to 2026"
    x-axis ["Drifted", "Silent drift", "Fully stable"]
    y-axis "Packages" 0 --> 16
    bar [14, 11, 7]
```

```mermaid
xychart-beta
    title "Where the drift hides (packages)"
    x-axis ["Error messages", "Defaults & rendering", "Removed after warning", "Old release uninstallable"]
    y-axis "Packages" 0 --> 8
    bar [6, 6, 2, 3]
```

**RQ1.** 14 of 21 packages drifted within probe coverage — a lower
bound, since probes cover a fraction of each API.

**RQ2.** 11 of 14 drifting packages drifted silently. Localization of 6 drifts (97 era runs) found 4 changelogged, 1 vague, 1 absent (click 8.4.0), none warned, all in minor/major releases. The consistently
warned changes were removals in numpy/pandas — deprecation policy
works where it is applied; it is simply not applied to messages and
defaults.

**RQ3.** Drift by type: error messages (5 packages), defaults &
rendering (4), removed-after-warning (2), uninstallable old release
(1). No happy-path computation changed in any package.

Notable cases: httpx flipped query-space encoding twice in five
years, silently both times — any client asserting on encoded URLs
broke twice. pytest reformatted the `raises` mismatch message in two
consecutive major eras. pandas 3.1 changed the default string dtype
with no warning in any measured era. flask's redirect `Location`
went from absolute to relative — spec-compliant either way, observable
to every client.

## 4. Extended results

**Multi-version rate.** For 10 packages we ran probes across 12
versions each (110 consecutive sampled pairs): 15 pairs drifted
(13.6%). By bump type: major 2/17 (11.8%), minor 13/60 (21.7%),
**patch 0/33 (0%)**. Semver holds at patch level in this sample;
drift is a minor-release phenomenon. Sampled pairs are not adjacent
releases, so per-pair rates upper-bound per-release rates.
(`multi-version-results.md`)

**Changelog audit.** Across 21 localized drifts: 11 documented,
8 vague, 2 undocumented. The modal failure is *vague*: maintainers
document the feature but not the observable message/default change
(e.g. typer "Update metavar printing"). Undocumented: click 8.4.0
error quotes, and langchain-core 0.1.5 — a patch release — flipping
its JSON parser from swallowing errors to raising. None of the 21
was preceded by a deprecation warning. (`changelog-audit.md`,
`drift-localization.md`)

**RQ4: static prediction.** Top-level API-surface churn correlates
weakly with behavioral drift (Spearman rho = 0.36, 40 era pairs);
9 of 23 drifting pairs removed nothing at top level. Against the
PyPI API Drift dataset (17 covered pairs), rho = 0.60, but pandas
shows 418 breaking symbols with no behavioral drift while httpx
flipped encoding with 7. Static diff is a risk signal, not a
substitute for execution. (`rq4-static-vs-behavioral.md`)

## 5. Work in progress

1. Taxonomy double-labelling with agreement statistics.
2. Expanding multi-version measurement beyond 10 packages.
3. Agent migration-repair experiment (report vs no report).

## 6. Threats to validity

- **Probe coverage** is partial and happy-path-leaning; all rates are
  lower bounds.
- **Interpreter confound:** old libraries on a modern Python emit
  warnings caused by the host interpreter, not the library; flagged
  and excluded from drift counts.
- **Transitive pins:** era-appropriate pins change the measured
  environment; documented per package.
- **Popular-package scope:** results may not generalize to the long
  tail, where maintenance is thinner and drift plausibly worse.

## 7. Reproducibility

Every probe and era file is in `research/probes/`; every report in
`research/pilot-*.md`. Reproduce any row with:

```bash
uvx dep-time-machine run --snippet research/probes/click_probe.py \
  --eras research/probes/eras_click.json --normalize
```

## References

Verified citations and BibTeX: `related-work.md` (10 works:
PyPI API Drift, BBCFixer/BBCBench, POLLUX, Mostafa et al., LLM SDK
study, Raemaekers et al., Ochoa et al., Kong et al., Rombaut et al.,
Di Lauro et al.).

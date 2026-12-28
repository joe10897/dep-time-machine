# Agent migration-repair experiment (pilot)

Does giving a coding agent a dep-time-machine drift report help it fix
code broken by a dependency upgrade, compared with only the failing
test output?

## Design

8 repair tasks derived from real measured drifts (see
`../changelog-audit.md`). Each task in `tasks/<name>/` has user
`code.py`, a `check.py` test, and `eras.json` (old/new pins). Every
task was verified by execution: check passes on old, fails on new.

| Task | Drift | Old → New |
| --- | --- | --- |
| click-error-quotes | error message quotes | 8.1.7 → 8.5.1 |
| httpx-encoding | query space encoding | 0.27.2 → 0.29.0 |
| redis-pool-cap | pool cap default | 5.2.1 → 8.2.1 |
| langchain-parser | parser swallow → raise | 0.1.4 → 0.3.28 |
| pandas-str-dtype | string dtype default | 2.2.3 → 3.1.2 |
| pillow-font-metrics | default font metrics | 10.0.0 → 11.0.0 |
| pytest-raises-message | raises message format | 6.2.5 → 8.3.4 |
| flask-redirect | redirect Location relative | 2.0.2 → 3.0.3 |

Two conditions, one fresh subagent per task × condition, single
attempt, no tools, reply with fixed code only:

- **A (test only):** code.py + check.py + failing output on new version.
- **B (test + drift report):** A plus the dep-time-machine drift
  summary (old vs new observed behaviour, introducing version,
  documented or not).

Fixes in `fixes/<task>-<A|B>.py`, verified by re-running check.py in
both era venvs.

## Threats to validity

- **Subagent-as-agent proxy:** repair agents are Muse subagents, not
  a deployed coding-agent product with repo tools, iteration, or test
  execution. Single-shot, no feedback loop.
- **Small n:** 8 tasks, one model, one attempt each. No significance
  claims possible.
- **Task selection:** tasks were chosen from known drifts and written
  to be small; real migration breakage is messier and the failing
  test rarely isolates the drift this cleanly.
- **Ceiling effect:** a strong model may fix most tasks from the
  failing output alone, leaving no room for the report to help.
- **Report format:** B received a one-line drift summary, not the
  full HTML/Markdown report a user would attach.

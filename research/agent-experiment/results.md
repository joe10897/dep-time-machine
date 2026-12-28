# Pilot results (2026-12-29)

Verified by executing each fix's check.py in old and new era venvs.

| Task | A: test only | B: test + drift report |
| --- | --- | --- |
| click-error-quotes | pass | pass |
| httpx-encoding | pass | pass |
| redis-pool-cap | pass | pass |
| langchain-parser | pass | pass |
| pandas-str-dtype | pass | pass |
| pillow-font-metrics | pass | **fail** |
| pytest-raises-message | pass | pass |
| flask-redirect | pass | pass |
| **Total (new version)** | **8/8** | **7/8** |

## Reading

Null-to-negative pilot: the drift report did not help on these tasks.
Condition A hit a ceiling (8/8) — failing-test output already
contained the diagnostic information for 7 of 8 tasks (assertion
values like `100`, `/new`, `a+b%26c` point straight at the fix).

The one B failure is instructive: pillow B, told the default font
changed and `load_default(size=...)` exists, guessed `size=14` and
missed the width window; pillow A simply adjusted padding (+15) and
passed. The report steered B toward a more "principled" but
unverified fix. Note A pillow fix breaks the old era (padding tuned
to new metrics); most other fixes pass both eras.

## What a real study needs

- Harder tasks where the failing output does not reveal the cause
  (silent defaults with downstream symptoms, encoding flips).
- Agents with tools and iteration; measure attempts/time/tokens, not
  just single-shot success.
- Multiple models, repeated trials, pre-registered analysis.
- Full drift report (HTML) vs one-line summary as separate arms.

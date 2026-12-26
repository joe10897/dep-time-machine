# Contributing to dep-time-machine

Welcome! dep-time-machine is a small, stdlib-only Python CLI that runs the
same snippet under different dependency versions and diffs the behaviour.
It is built in the open, and developers of every level are welcome here —
first pull request or hundredth, there is a place for you.

## Quick setup

Requires Python ≥ 3.10. No runtime dependencies.

```bash
git clone https://github.com/joe10897/dep-time-machine
cd dep-time-machine
pip install -e .
python tests/test_smoke.py   # 15 tests, no network, runs in a second
```

Try a demo end to end (this one installs real packages into temp venvs):

```bash
dep-time-machine run --snippet examples/demo_migration.py --eras examples/eras.json
```

## Good first contributions

- **A new demo era.** Pick a library with a famous breaking change
  (`requests`, `click`, `numpy`, `sqlalchemy`, `django`…), write a small
  snippet in `examples/` that behaves differently across versions, add an
  eras file, generate the sample report, and add a short README section.
  A demo is a complete, self-contained contribution.
- **Docs and translations.** Clearer wording, a translated README section,
  or a real-world upgrade story all help.
- **Bug reports with a reproduction.** For this project, the perfect bug
  report is a snippet plus an eras file that shows the wrong behaviour.

## Bigger roadmap items

- Venv caching + parallel era execution (repeat runs should take seconds)
- Python-version eras (different interpreters, not just packages)
- Return-value capture, HTML reports, pairwise diffs
- A GitHub Action wrapper around `--fail-on-diff`

Open an issue before starting a big one, so we can agree on the shape
together. Small fixes can go straight to a PR.

## Pull request checklist

- [ ] `python tests/test_smoke.py` passes
- [ ] New behaviour has a test in `tests/test_smoke.py` (stdlib only,
      no network, no real venvs in unit tests)
- [ ] README updated if you changed CLI flags, output format, or demos
- [ ] Sample reports regenerated if output format changed
- [ ] Commit message says what changed and why, in plain words

## Project principles

- **Stdlib only at runtime.** If it needs a dependency, it probably
  belongs in a demo, not in the tool.
- **Actually executed, not guessed.** We run the code; we do not infer
  behaviour from static analysis.
- **Readable errors.** A malformed eras file should produce a sentence a
  human can act on, never a traceback.
- **Small and sharp.** One job, done well, beats a platform.

## Say hello

Not sure where to start? Open an issue, tell us what you are interested
in, and we will find a first task together. Questions are welcome too —
if something in the README confused you, that is a documentation bug and
we want to know.

Thank you for helping build this. ⭐

---
name: dep-time-machine
description: Verify Python dependency upgrades and migrations by actually running the same snippet under old and new pinned versions and diffing stdout, stderr, exit code, and warnings. Use when upgrading a library (e.g. pydantic v1 to v2), checking whether behaviour changed between versions, reproducing a "worked before the upgrade" bug, or gating an upgrade in CI.
---

# dep-time-machine

Run the same Python snippet under different dependency eras and diff the
behaviour. Each era gets an isolated venv with its pinned packages; the
tool captures stdout, stderr, exit code, installed versions, and a
warnings summary, then shows unified diffs between consecutive eras.

This proves behaviour by execution. It complements static API-diff tools
and code-rewrite tools (e.g. bump-pydantic): let those say what changed
or rewrite the code, then use this to verify what actually happens.

## When to use

- Before merging a dependency upgrade: does the code still behave the same?
- After an automated migration/rewrite: did the rewrite preserve behaviour?
- Reproducing a regression: which version changed the output or error?
- Checking deprecation warnings that will become breakage in the next major.

## How to run

Zero-install (preferred):

```bash
uvx dep-time-machine run --snippet snippet.py --eras eras.json
```

Or `pipx run dep-time-machine ...`, or `pip install dep-time-machine`
then `dep-time-machine run ...`. Requires Python >= 3.10 and network
access for pip installs inside the era venvs.

## Workflow

1. Write a small snippet that exercises the behaviour in question.
   Print results; return values are only compared if printed. Catch
   exceptions inside the snippet and print them, so one era failing does
   not hide the others. Try both the old and new API styles in one
   snippet when migrating.
2. Write an eras file (JSON or TOML). Each era is a name plus pinned
   packages:

   ```json
   {"eras": [
     {"name": "before", "label": "pydantic v1", "packages": ["pydantic==1.10.13"]},
     {"name": "after",  "label": "pydantic v2", "packages": ["pydantic==2.11.0"]}
   ]}
   ```

   Era names: letters, digits, `.`, `_`, `-`. Packages must be a list of
   requirement strings; extras and ranges are allowed.
3. Run it. Useful flags:
   - `--normalize` — ignore paths, addresses, timestamps, and doc-link
     version numbers when diffing
   - `--html report.html` — shareable single-file HTML report (era cards,
     warnings, coloured diffs); good for attaching to a PR
   - `--fail-on-diff` — exit 1 if behaviour drifts (CI gate; combine
     with `--normalize`)
   - `--report out.md` / `--json out.json` — save the full report
   - Era venvs are cached by pins, so repeat runs are fast; `--no-cache`
     forces a fresh build
   - `-q` — summary, warnings, and diffs only
4. Read the output in this order:
   - Summary table: exit codes and warning counts per era
   - Warnings summary: which warnings are new or gone in each era —
     new deprecation warnings are tomorrow's breakage
   - Diffs: exact stdout/stderr changes between consecutive eras.
     `identical` (especially with `--normalize`) means behaviour held.
     A `skipped (install failed)` pair means that era never ran; fix
     the pin before drawing conclusions.

## Notes

- Snippets run with `-W default`, so library-internal deprecation
  warnings are shown instead of hidden.
- Each run rebuilds era venvs, so a 3-era run takes roughly 20-30
  seconds. That is normal; do not retry just because it is slow.
- The tool runs the snippet with the host environment inherited. Set
  env vars explicitly before running if the snippet depends on them.
- Report findings as observed behaviour per version, quoting the diff,
  not as guesses about what the library probably does.

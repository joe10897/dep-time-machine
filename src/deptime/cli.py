"""CLI: ``python -m deptime run --snippet examples/demo.py --eras examples/eras.json``."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .diffing import diff_section, has_drift, render_text, summary_table, warnings_summary, write_report
from .htmlreport import write_html_report
from .runner import load_eras, run_all


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="dep-time-machine",
        description="Run one Python snippet under different dependency eras and diff the behaviour.",
    )
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command", required=True)

    run = sub.add_parser("run", help="Run a snippet under each era and show the diff.")
    run.add_argument("--snippet", required=True, help="Python file to run in every era.")
    run.add_argument("--eras", required=True, help="Eras file (.json or .toml).")
    run.add_argument("--timeout", type=float, default=60.0, help="Seconds per snippet run (default: 60).")
    run.add_argument(
        "--install-timeout", type=float, default=300.0, help="Seconds allowed for pip install per era (default: 300)."
    )
    run.add_argument("--report", help="Also write a Markdown report to this path.")
    run.add_argument("--json", dest="json_out", help="Also write raw results (JSON) to this path.")
    run.add_argument("--html", dest="html_out", help="Also write a standalone HTML report to this path.")
    run.add_argument("--keep-venvs", action="store_true", help="Keep the per-era venvs (debugging).")
    run.add_argument("--no-cache", action="store_true", help="Do not reuse cached era venvs.")
    run.add_argument("--cache-dir", help="Directory for cached era venvs (default: ~/.cache/dep-time-machine/venvs).")
    run.add_argument(
        "--normalize",
        action="store_true",
        help="Normalize paths, addresses, timestamps and doc-link versions before diffing.",
    )
    run.add_argument(
        "--fail-on-diff",
        action="store_true",
        help="Exit 1 if behaviour drifts between eras (CI mode). Combine with --normalize to ignore noise.",
    )
    run.add_argument("--capture-result", action="store_true", help="Also capture a RESULT variable defined by the snippet (repr diffed like stdout).")
    run.add_argument("--jobs", type=int, default=1, help="Run eras in parallel (default: 1).")
    run.add_argument("-q", "--quiet", action="store_true", help="Print only the summary, warnings and diffs.")

    bisect = sub.add_parser("bisect", help="Find the exact release where behaviour changed.")
    bisect.add_argument("--snippet", required=True, help="Python file to run under each candidate version.")
    bisect.add_argument("--package", required=True, help="Package to bisect, e.g. click.")
    bisect.add_argument("--from", dest="good", required=True, help="Version with the old behaviour.")
    bisect.add_argument("--to", dest="bad", required=True, help="Version with the new behaviour.")
    bisect.add_argument("--pin", action="append", default=[], help="Extra pin for every era, e.g. werkzeug==2.0.3 (repeatable).")
    bisect.add_argument("--timeout", type=float, default=60.0, help="Seconds per snippet run (default: 60).")
    bisect.add_argument("--cache-dir", help="Directory for cached era venvs.")
    bisect.add_argument("--json", dest="json_out", help="Also write the bisect result (JSON) to this path.")
    bisect.add_argument("--include-stderr", action="store_true", help="Treat stderr changes as behaviour change (default: stdout + exit code only).")
    return p


def _cmd_run(args: argparse.Namespace) -> int:
    try:
        eras = load_eras(args.eras)
    except (FileNotFoundError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if not Path(args.snippet).exists():
        print(f"error: snippet not found: {args.snippet}", file=sys.stderr)
        return 2

    print(f"Running {args.snippet} under {len(eras)} era(s): {', '.join(e.display for e in eras)}")
    results = run_all(
        eras, args.snippet, timeout=args.timeout, install_timeout=args.install_timeout, keep_venvs=args.keep_venvs,
        cache_dir=args.cache_dir, use_cache=not args.no_cache, jobs=args.jobs, capture_result=args.capture_result
    )

    failed = [r for r in results if not r.install_ok]
    for r in failed:
        print(f"\n!! {r.era}: install failed\n{r.install_error}", file=sys.stderr)

    if args.quiet:
        print(summary_table(results))
        print("\n## Warnings\n")
        print(warnings_summary(results))
        print("## Diffs\n")
        print(diff_section(results, normalize=args.normalize))
    else:
        print(render_text(results, normalize=args.normalize))

    if args.report:
        path = write_report(results, args.report, args.snippet, args.eras, normalize=args.normalize)
        print(f"\nReport written to {path}")
    if args.html_out:
        path = write_html_report(results, args.html_out, args.snippet, args.eras, normalize=args.normalize)
        print(f"HTML report written to {path}")
    if args.json_out:
        out = Path(args.json_out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(
            json.dumps([r.to_dict() for r in results], indent=2, ensure_ascii=False), encoding="utf-8"
        )
        print(f"Results written to {out}")

    if failed:
        return 1
    if args.fail_on_diff and has_drift(results, normalize=args.normalize):
        print("Behaviour drift detected between eras (--fail-on-diff).", file=sys.stderr)
        return 1
    # Non-zero snippet exit in every era is worth flagging, not failing the tool.
    return 0


def _cmd_bisect(args) -> int:
    from .bisect import bisect_drift

    try:
        result = bisect_drift(
            args.snippet, args.package, args.good, args.bad,
            extra_pins=args.pin, timeout=args.timeout, cache_dir=args.cache_dir, include_stderr=args.include_stderr,
        )
    except (ValueError, FileNotFoundError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.json_out:
        Path(args.json_out).write_text(json.dumps(result, indent=2), encoding="utf-8")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    if args.command == "run":
        return _cmd_run(args)
    if args.command == "bisect":
        return _cmd_bisect(args)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())

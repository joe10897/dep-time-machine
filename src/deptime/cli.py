"""CLI: ``python -m deptime run --snippet examples/demo.py --eras examples/eras.json``."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .diffing import render_text, write_report
from .runner import load_eras, run_all


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="deptime",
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
    run.add_argument("--keep-venvs", action="store_true", help="Keep the per-era venvs (debugging).")
    run.add_argument("-q", "--quiet", action="store_true", help="Print only the summary table and diffs.")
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
        eras, args.snippet, timeout=args.timeout, install_timeout=args.install_timeout, keep_venvs=args.keep_venvs
    )

    failed = [r for r in results if not r.install_ok]
    for r in failed:
        print(f"\n!! {r.era}: install failed\n{r.install_error}", file=sys.stderr)

    text = render_text(results)
    if args.quiet:
        # Summary table + diffs only: the first block and the diff block.
        from .diffing import diff_section, summary_table

        print(summary_table(results))
        print("\n## Diffs\n")
        print(diff_section(results))
    else:
        print(text)

    if args.report:
        path = write_report(results, args.report, args.snippet, args.eras)
        print(f"\nReport written to {path}")
    if args.json_out:
        out = Path(args.json_out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps([r.to_dict() for r in results], indent=2))
        print(f"Results written to {out}")

    if failed:
        return 1
    # Non-zero snippet exit in every era is worth flagging, not failing the tool.
    return 0


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    if args.command == "run":
        return _cmd_run(args)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())

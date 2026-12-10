"""Side-by-side comparison of era results: summary table, unified diffs, report."""

from __future__ import annotations

import difflib
from pathlib import Path

from .runner import EraResult


def _unified_diff(before: str, after: str, from_label: str, to_label: str, stream: str) -> str:
    lines = list(
        difflib.unified_diff(
            before.splitlines(keepends=True),
            after.splitlines(keepends=True),
            fromfile=f"{from_label} {stream}",
            tofile=f"{to_label} {stream}",
        )
    )
    return "".join(lines)


def _pinned_versions(result: EraResult) -> str:
    """Versions of the packages the era pinned (fall back to all installed)."""
    shown = []
    for spec in result.packages_requested:
        name = spec.split("==")[0].split(">=")[0].split("~=")[0].strip()
        # pip list normalises names; match case-insensitively
        match = next((v for k, v in result.installed.items() if k.lower().replace("-", "_") == name.lower().replace("-", "_")), None)
        shown.append(f"{name}=={match}" if match else spec)
    return ", ".join(shown) if shown else "(no pins)"


def summary_table(results: list[EraResult]) -> str:
    """One row per era: exit code, output size, and what was actually installed."""
    headers = ["Era", "Exit", "Stdout", "Stderr", "Time", "Installed"]
    rows = []
    for r in results:
        status = "OK" if r.install_ok else "INSTALL FAILED"
        exit_s = "timeout" if r.timed_out else (str(r.exit_code) if r.exit_code is not None else "—")
        rows.append(
            [
                r.era,
                f"{exit_s} ({status})" if not r.install_ok else exit_s,
                f"{len(r.stdout.splitlines())} lines",
                f"{len(r.stderr.splitlines())} lines",
                f"{r.duration_s}s",
                _pinned_versions(r),
            ]
        )
    widths = [max(len(h), max((len(row[i]) for row in rows), default=0)) for i, h in enumerate(headers)]
    sep = " | ".join("-" * w for w in widths)
    head = " | ".join(h.ljust(widths[i]) for i, h in enumerate(headers))
    body = "\n".join(" | ".join(c.ljust(widths[i]) for i, c in enumerate(row)) for row in rows)
    return f"{head}\n{sep}\n{body}"


def diff_section(results: list[EraResult]) -> str:
    """Unified diffs of stdout/stderr between consecutive eras."""
    if len(results) < 2:
        return "Only one era ran — nothing to diff.\n"
    parts: list[str] = []
    for a, b in zip(results, results[1:]):
        for stream in ("stdout", "stderr"):
            text_a, text_b = getattr(a, stream), getattr(b, stream)
            if text_a == text_b:
                parts.append(f"--- {stream}: {a.era} → {b.era}: identical ---\n")
                continue
            diff = _unified_diff(text_a, text_b, a.era, b.era, stream)
            parts.append(f"--- {stream}: {a.era} → {b.era} ---\n{diff}")
    return "\n".join(parts)


def render_text(results: list[EraResult]) -> str:
    """Full human-readable output: summary table, per-era output, diffs."""
    out = ["# dep-time-machine results\n", "## Summary\n", summary_table(results), ""]
    for r in results:
        out.append(f"## {r.era}\n")
        if not r.install_ok:
            out.append(f"Install failed:\n{r.install_error}\n")
            continue
        out.append(f"Exit code: {r.exit_code}  |  {r.duration_s}s  |  {_pinned_versions(r)}\n")
        out.append("### stdout\n```\n" + r.stdout.rstrip("\n") + "\n```\n")
        if r.stderr.strip():
            out.append("### stderr\n```\n" + r.stderr.rstrip("\n") + "\n```\n")
    out.append("## Diffs (consecutive eras)\n")
    out.append(diff_section(results))
    return "\n".join(out).rstrip("\n") + "\n"


def render_markdown(results: list[EraResult], snippet: str, eras_file: str) -> str:
    """Markdown report: same content as render_text, with a header."""
    return (
        f"# dep-time-machine report\n\n"
        f"Snippet: `{snippet}`  ·  Eras: `{eras_file}`\n\n" + render_text(results)
    )


def write_report(results: list[EraResult], path: str | Path, snippet: str, eras_file: str) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_markdown(results, snippet, eras_file))
    return path

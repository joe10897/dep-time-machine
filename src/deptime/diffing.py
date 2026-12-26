"""Side-by-side comparison of era results: summary, warnings, diffs, report."""

from __future__ import annotations

import difflib
import re
from collections import Counter
from pathlib import Path

from .runner import EraResult

# ---------------------------------------------------------------------------
# Installed versions
# ---------------------------------------------------------------------------

_REQ_NAME_RE = re.compile(r"^\s*([A-Za-z0-9][A-Za-z0-9._-]*[A-Za-z0-9]|[A-Za-z0-9])")


def _requirement_name(spec: str) -> str:
    """Distribution name from a requirement spec.

    Handles extras (``pydantic[email]==2``), ranges (``pydantic<3``),
    environment markers, and direct URLs (``pydantic @ https://...``).
    """
    match = _REQ_NAME_RE.match(spec)
    return match.group(0).strip() if match else spec.strip()


def _pinned_versions(result: EraResult) -> str:
    """Versions of the packages the era pinned, as actually installed."""
    shown = []
    for spec in result.packages_requested:
        name = _requirement_name(spec)
        # pip list normalises names; match case- and separator-insensitively
        match = next(
            (v for k, v in result.installed.items() if k.lower().replace("-", "_") == name.lower().replace("-", "_")),
            None,
        )
        shown.append(f"{name}=={match}" if match else spec)
    return ", ".join(shown) if shown else "(no pins)"


# ---------------------------------------------------------------------------
# Warnings
# ---------------------------------------------------------------------------

# stderr warning lines look like:
#   /path/to/snippet.py:42: PydanticDeprecatedSince20: The `dict` method ...
#   /path/to/_config.py:373: UserWarning: Valid config keys have changed ...
_WARNING_RE = re.compile(
    r"^(?:.*?:\d+:\s*)?([A-Z][A-Za-z0-9_]*(?:Warning|Deprecated[A-Za-z0-9_]*)):\s*(.+)$"
)
_URL_RE = re.compile(r"https?://\S+")
_VERSION_IN_URL_RE = re.compile(r"(/\d+\.\d+(?:\.\d+)?/)")


def _warning_key(category: str, message: str) -> tuple[str, str]:
    """Identity of a warning for cross-era comparison.

    Doc links embed the library version (errors.pydantic.dev/2.11/ vs
    /2.14/); without stripping them, the same warning looks new in
    every era.
    """
    normalised = _URL_RE.sub("<url>", message).strip()
    return (category, normalised)


def parse_warnings(stderr: str) -> list[tuple[str, str]]:
    """(category, message) for each warning line in stderr, in order."""
    warnings = []
    for line in stderr.splitlines():
        match = _WARNING_RE.match(line.strip())
        if match:
            warnings.append((match.group(1), match.group(2).strip()))
    return warnings


def warnings_summary(results: list[EraResult]) -> str:
    """Per-era warning counts plus what appeared/disappeared between eras."""
    per_era: list[tuple[str, list[tuple[str, str]]]] = [
        (r.era, parse_warnings(r.stderr) if r.install_ok else []) for r in results
    ]
    if not any(warnings for _, warnings in per_era):
        return "No warnings captured in stderr.\n"
    lines: list[str] = []
    for era, warnings in per_era:
        if not warnings:
            lines.append(f"- {era}: no warnings")
            continue
        counts = Counter(category for category, _ in warnings)
        by_category = ", ".join(f"{category} x{count}" for category, count in sorted(counts.items()))
        lines.append(f"- {era}: {len(warnings)} warning(s) ({by_category})")
        seen: set[tuple[str, str]] = set()
        for category, message in warnings:
            key = _warning_key(category, message)
            if key in seen:
                continue
            seen.add(key)
            short = message if len(message) <= 140 else message[:137] + "..."
            lines.append(f"  - {category}: {short}")
    for (era_a, warnings_a), (era_b, warnings_b) in zip(per_era, per_era[1:]):
        keys_a = {_warning_key(c, m) for c, m in warnings_a}
        keys_b = {_warning_key(c, m) for c, m in warnings_b}
        for category, message in sorted(keys_b - keys_a):
            lines.append(f"- New in {era_b}: {category}: {message[:140]}")
        for category, message in sorted(keys_a - keys_b):
            lines.append(f"- Gone in {era_b}: {category}: {message[:140]}")
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# Normalization
# ---------------------------------------------------------------------------

_UNIX_PATH_RE = re.compile(r"(?<!>)(?:/[\w.@+-]+)+(?=:\d+:|/|\s|$)")
_WINDOWS_PATH_RE = re.compile(r"[A-Za-z]:\\(?:[\w.@+-]+\\)*[\w.@+-]*")
_TEMP_VENV_RE = re.compile(r"/(?:tmp|var/folders)/[^\s:'\"]*?/venv-[^/\s:'\"]+")
_ADDRESS_RE = re.compile(r"0x[0-9a-fA-F]{6,}")
_ISO_TIME_RE = re.compile(r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?")


def normalize_text(text: str) -> str:
    """Replace run-specific noise so diffs show behaviour, not environment.

    Absolute paths, temp venv paths, memory addresses, timestamps, and
    version numbers inside URLs (doc links) become placeholders.
    """
    # Protect URLs from the path replacer; only their version segment
    # (doc links like errors.pydantic.dev/2.11/) is noise.
    urls: list[str] = []

    def _stash_url(match: re.Match) -> str:
        urls.append(_VERSION_IN_URL_RE.sub("/<version>/", match.group(0)))
        return f"\x00{len(urls) - 1}\x00"

    text = _URL_RE.sub(_stash_url, text)
    text = _TEMP_VENV_RE.sub("<venv>", text)
    text = _WINDOWS_PATH_RE.sub("<path>", text)
    text = _UNIX_PATH_RE.sub("<path>", text)
    text = _ADDRESS_RE.sub("0x...", text)
    text = _ISO_TIME_RE.sub("<time>", text)
    for i, url in enumerate(urls):
        text = text.replace(f"\x00{i}\x00", url)
    return text


def _maybe_normalize(text: str, normalize: bool) -> str:
    return normalize_text(text) if normalize else text


# ---------------------------------------------------------------------------
# Summary, diffs, drift
# ---------------------------------------------------------------------------


def summary_table(results: list[EraResult]) -> str:
    """One row per era: exit code, output size, warnings, installed versions."""
    headers = ["Era", "Exit", "Stdout", "Stderr", "Warnings", "Time", "Installed"]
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
                str(len(parse_warnings(r.stderr))) if r.install_ok else "—",
                f"{r.duration_s}s",
                _pinned_versions(r),
            ]
        )
    widths = [max(len(h), max((len(row[i]) for row in rows), default=0)) for i, h in enumerate(headers)]
    sep = " | ".join("-" * w for w in widths)
    head = " | ".join(h.ljust(widths[i]) for i, h in enumerate(headers))
    body = "\n".join(" | ".join(c.ljust(widths[i]) for i, c in enumerate(row)) for row in rows)
    return f"{head}\n{sep}\n{body}"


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


def diff_section(results: list[EraResult], normalize: bool = False) -> str:
    """Unified diffs of stdout/stderr between consecutive eras.

    Pairs involving an install failure are marked skipped instead of
    diffing against empty output, which would look like a behaviour
    change when nothing actually ran.
    """
    if len(results) < 2:
        return "Only one era ran — nothing to diff.\n"
    parts: list[str] = []
    for a, b in zip(results, results[1:]):
        if not (a.install_ok and b.install_ok):
            failed = a.era if not a.install_ok else b.era
            parts.append(f"--- {a.era} → {b.era}: skipped (install failed in {failed}) ---\n")
            continue
        for stream in ("stdout", "stderr"):
            text_a = _maybe_normalize(getattr(a, stream), normalize)
            text_b = _maybe_normalize(getattr(b, stream), normalize)
            if text_a == text_b:
                parts.append(f"--- {stream}: {a.era} → {b.era}: identical ---\n")
                continue
            diff = _unified_diff(text_a, text_b, a.era, b.era, stream)
            parts.append(f"--- {stream}: {a.era} → {b.era} ---\n{diff}")
    return "\n".join(parts)


def has_drift(results: list[EraResult], normalize: bool = False) -> bool:
    """True if behaviour differs between consecutive eras that both ran.

    Compares stdout, stderr, exit code, and timeout. Install failures
    are not drift (the CLI already fails on those separately).
    """
    for a, b in zip(results, results[1:]):
        if not (a.install_ok and b.install_ok):
            continue
        if a.exit_code != b.exit_code or a.timed_out != b.timed_out:
            return True
        if _maybe_normalize(a.stdout, normalize) != _maybe_normalize(b.stdout, normalize):
            return True
        if _maybe_normalize(a.stderr, normalize) != _maybe_normalize(b.stderr, normalize):
            return True
    return False


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------


def _fenced(text: str) -> str:
    """Markdown code block whose fence outlasts any backticks in the text."""
    longest = max((len(run) for run in re.findall(r"`+", text)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"{fence}\n{text.rstrip(chr(10))}\n{fence}\n"


def render_text(results: list[EraResult], normalize: bool = False) -> str:
    """Full human-readable output: summary, warnings, per-era output, diffs."""
    out = ["# dep-time-machine results\n", "## Summary\n", summary_table(results), ""]
    out.append("## Warnings\n")
    out.append(warnings_summary(results))
    for r in results:
        out.append(f"## {r.era}\n")
        if not r.install_ok:
            out.append("Install failed:\n" + _fenced(r.install_error))
            continue
        out.append(f"Exit code: {r.exit_code}  |  {r.duration_s}s  |  {_pinned_versions(r)}\n")
        out.append("### stdout\n" + _fenced(r.stdout))
        if r.stderr.strip():
            out.append("### stderr\n" + _fenced(r.stderr))
    out.append("## Diffs (consecutive eras)\n")
    out.append(diff_section(results, normalize=normalize))
    return "\n".join(out).rstrip("\n") + "\n"


def render_markdown(
    results: list[EraResult], snippet: str, eras_file: str, normalize: bool = False
) -> str:
    """Markdown report: same content as render_text, with a header."""
    return (
        f"# dep-time-machine report\n\n"
        f"Snippet: `{snippet}`  ·  Eras: `{eras_file}`\n\n" + render_text(results, normalize=normalize)
    )


def write_report(
    results: list[EraResult], path: str | Path, snippet: str, eras_file: str, normalize: bool = False
) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_markdown(results, snippet, eras_file, normalize=normalize), encoding="utf-8")
    return path

"""Single-file HTML report: era cards, warnings, coloured diffs.

No external assets. A small inline script adds progressive enhancement
(diff view toggle, theme, copy button); everything readable works
without it, so the file can be attached to a PR, dropped into CI
artifacts, or opened from disk years later.
"""

from __future__ import annotations

import difflib
import html
from collections import Counter
from pathlib import Path

from .diffing import _maybe_normalize, _pinned_versions, _unified_diff, _warning_key, has_drift, parse_warnings
from .runner import EraResult

_SCRIPT = "<script>\nconst $=id=>document.getElementById(id);\nfunction setView(sbs){document.querySelectorAll('.view-unified').forEach(e=>e.hidden=sbs);\n document.querySelectorAll('.view-sbs').forEach(e=>e.hidden=!sbs);\n $('btn-unified').classList.toggle('on',!sbs);$('btn-sbs').classList.toggle('on',sbs);}\nif($('btn-sbs')){$('btn-sbs').onclick=()=>setView(true);$('btn-unified').onclick=()=>setView(false);}\n$('btn-theme').onclick=()=>{const l=document.body.classList.toggle('light');\n $('btn-theme').textContent=l?'Dark':'Light';};\n$('btn-copy').onclick=async()=>{try{await navigator.clipboard.writeText(\n 'uvx dep-time-machine run --snippet your_snippet.py --eras eras.json --html report.html');\n $('btn-copy').textContent='Copied';}catch(e){$('btn-copy').textContent='Copy failed';}};\n</script>"

_CSS = """
:root { color-scheme: dark; }
* { box-sizing: border-box; }
body { margin: 0; background: #0b1020; color: #e6e9f5;
  font-family: -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; }
main { max-width: 1080px; margin: 0 auto; padding: 28px 24px 64px; }
nav { position: sticky; top: 0; z-index: 10; background: rgba(11,16,32,.92);
  backdrop-filter: blur(8px); border-bottom: 1px solid #26305a;
  padding: 10px 24px; display: flex; gap: 18px; font-size: 13.5px; }
nav a { color: #9aa3c0; text-decoration: none; font-weight: 600; }
nav a:hover { color: #fff; }
nav .brand { color: #fff; font-weight: 800; margin-right: auto; }
.kpis { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; margin: 18px 0 6px; }
.kpi { background: #141a30; border: 1px solid #26305a; border-radius: 12px; padding: 12px 16px; }
.kpi .n { font-size: 26px; font-weight: 800; }
.kpi .l { color: #9aa3c0; font-size: 12.5px; margin-top: 2px; }
.kpi.alert .n { color: #ffd9a8; } .kpi.ok .n { color: #7ee2a8; }
h1 { font-size: 30px; margin: 0 0 6px; letter-spacing: -0.5px; }
h2 { font-size: 19px; margin: 36px 0 14px; }
.sub { color: #9aa3c0; font-size: 14px; margin: 0 0 22px; }
.sub code { color: #c9d2f2; }
.verdict { border-radius: 12px; padding: 14px 18px; font-size: 15px; font-weight: 600; }
.verdict.drift { background: #3a2410; border: 1px solid #b97a2a; color: #ffd9a8; }
.verdict.clean { background: #0f2e1d; border: 1px solid #2a9d5c; color: #a8f0c6; }
.verdict.failed { background: #3a1016; border: 1px solid #b93a4a; color: #ffb8c2; }
.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 14px; }
.card { background: #141a30; border: 1px solid #26305a; border-radius: 14px; padding: 16px 18px; }
.card .era { font-size: 22px; font-weight: 700; }
.card .pin { color: #9aa3c0; font-size: 13px; margin: 4px 0 12px; word-break: break-all; }
.card .row { display: flex; justify-content: space-between; font-size: 13px; padding: 3px 0; color: #c9d2f2; }
.card .row b { color: #fff; }
.badge { display: inline-block; border-radius: 999px; padding: 1px 9px; font-size: 12px; font-weight: 700; }
.badge.new { background: #b97a2a; color: #14100a; }
.badge.gone { background: #2a9d5c; color: #08130d; }
.badge.fail { background: #b93a4a; color: #fff; }
ul.warn { list-style: none; padding: 0; margin: 0; }
ul.warn li { background: #141a30; border: 1px solid #26305a; border-radius: 10px;
  padding: 10px 14px; margin: 8px 0; font-size: 13.5px; }
ul.warn .cat { color: #ffd9a8; font-weight: 700; }
pre { background: #0d1328; border: 1px solid #26305a; border-radius: 12px; padding: 14px 16px;
  overflow-x: auto; font-size: 13px; line-height: 1.55;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }
pre .add { color: #7ee2a8; } pre .del { color: #ff9aa8; }
pre .hdr { color: #8fa2e0; font-weight: 700; } pre .meta { color: #9aa3c0; }
.diff-head { font-size: 14px; font-weight: 700; margin: 22px 0 8px; color: #c9d2f2; }
.identical { color: #7ee2a8; font-size: 14px; margin: 10px 0; }
.skipped { color: #ffb8c2; font-size: 14px; margin: 10px 0; }
details { margin: 10px 0; } summary { cursor: pointer; color: #c9d2f2; font-size: 14px; font-weight: 600; }
footer { color: #6b7494; font-size: 12.5px; margin-top: 48px; }
footer a { color: #8fa2e0; }
.timeline { display: flex; align-items: center; gap: 0; margin: 20px 4px 4px; }
.timeline .node { text-align: center; min-width: 74px; }
.timeline .dot { width: 16px; height: 16px; border-radius: 50%; margin: 0 auto;
  background: #2a9d5c; border: 3px solid #0b1020; box-shadow: 0 0 0 2px #2a9d5c; }
.timeline .node.warn .dot { background: #b97a2a; box-shadow: 0 0 0 2px #b97a2a; }
.timeline .node.fail .dot { background: #b93a4a; box-shadow: 0 0 0 2px #b93a4a; }
.timeline .yr { font-weight: 800; margin-top: 6px; }
.timeline .pin2 { color: #9aa3c0; font-size: 11.5px; }
.timeline .link { flex: 1; height: 3px; background: #26305a; border-radius: 2px; position: relative; }
.timeline .link.drift { background: #b97a2a; }
.timeline .link span { position: absolute; top: -22px; left: 50%; transform: translateX(-50%);
  font-size: 11px; color: #ffd9a8; white-space: nowrap; font-weight: 700; }
.wbar { height: 8px; background: #26305a; border-radius: 4px; margin: 8px 0 4px; overflow: hidden; }
.wbar i { display: block; height: 100%; background: #b97a2a; border-radius: 4px; }
.toolbar { display: flex; gap: 10px; flex-wrap: wrap; margin: 14px 0 4px; }
.toolbar button { background: #141a30; color: #c9d2f2; border: 1px solid #26305a;
  border-radius: 999px; padding: 6px 14px; font-size: 13px; font-weight: 600; cursor: pointer; }
.toolbar button:hover, .toolbar button.on { background: #26305a; color: #fff; }
table.sbs { width: 100%; border-collapse: collapse; font-size: 12.5px;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  background: #0d1328; border: 1px solid #26305a; border-radius: 12px; overflow: hidden; }
table.sbs td { padding: 3px 10px; vertical-align: top; width: 50%; white-space: pre-wrap; word-break: break-word; }
table.sbs tr.del td:first-child { background: rgba(185,58,74,.16); color: #ff9aa8; }
table.sbs tr.add td:last-child { background: rgba(42,157,92,.16); color: #7ee2a8; }
table.sbs tr.chg td:first-child { background: rgba(185,58,74,.16); color: #ff9aa8; }
table.sbs tr.chg td:last-child { background: rgba(42,157,92,.16); color: #7ee2a8; }
body.light { background: #f4f6fc; color: #16203c; }
body.light nav { background: rgba(244,246,252,.92); }
body.light .card, body.light .kpi, body.light ul.warn li, body.light .toolbar button { background: #fff; }
body.light pre, body.light table.sbs { background: #fff; }
body.light .sub, body.light .card .pin, body.light .kpi .l { color: #5a6480; }
body.light .card .row, body.light summary, body.light .diff-head { color: #33406b; }
body.light .card .row b, body.light nav .brand { color: #16203c; }
"""


def _esc(text: str) -> str:
    return html.escape(text, quote=True)


def _verdict(results: list[EraResult], normalize: bool) -> tuple[str, str]:
    failed = [r.era for r in results if not r.install_ok]
    if failed:
        return "failed", f"Install failed in: {', '.join(failed)} — those eras never ran."
    if has_drift(results, normalize=normalize):
        return "drift", "Behaviour drift detected between eras — see the diffs below."
    return "clean", "No behaviour drift — every era behaved identically."


def _exceptions(results: list[EraResult], normalize: bool) -> tuple[list[str], dict[str, int]]:
    """What needs attention first: changed streams, new warnings, exit changes."""
    items: list[str] = []
    changed = new_warnings = exit_changes = 0
    for a, b in zip(results, results[1:]):
        if not (a.install_ok and b.install_ok):
            failed = a.era if not a.install_ok else b.era
            items.append(f"Install failed in {failed} — {a.era} → {b.era} could not be compared")
            continue
        if a.exit_code != b.exit_code or a.timed_out != b.timed_out:
            exit_changes += 1
            items.append(f"Exit code changed {a.era} → {b.era}: {a.exit_code} → {b.exit_code}")
        for stream in ("stdout", "stderr"):
            if _maybe_normalize(getattr(a, stream), normalize) != _maybe_normalize(getattr(b, stream), normalize):
                changed += 1
                items.append(f"{stream} changed {a.era} → {b.era}")
        keys_a = {_warning_key(c, m) for c, m in parse_warnings(a.stderr)}
        for category, message in sorted({_warning_key(c, m) for c, m in parse_warnings(b.stderr)} - keys_a):
            new_warnings += 1
            items.append(f"New warning in {b.era}: {category}")
    stats = {"eras": len(results), "changed": changed, "new_warnings": new_warnings, "exit_changes": exit_changes}
    return items, stats


def _kpi_strip(stats: dict[str, int]) -> str:
    def kpi(n: int, label: str, cls: str = "") -> str:
        return f'<div class="kpi {cls}"><div class="n">{n}</div><div class="l">{label}</div></div>'
    return ('<div class="kpis">'
            + kpi(stats["eras"], "eras compared")
            + kpi(stats["changed"], "streams changed", "alert" if stats["changed"] else "ok")
            + kpi(stats["new_warnings"], "new warnings", "alert" if stats["new_warnings"] else "ok")
            + kpi(stats["exit_changes"], "exit-code changes", "alert" if stats["exit_changes"] else "ok")
            + "</div>")


def _timeline(results: list[EraResult], normalize: bool) -> str:
    nodes = []
    max_warn = max((len(parse_warnings(r.stderr)) if r.install_ok else 0 for r in results), default=0)
    for i, r in enumerate(results):
        warn = len(parse_warnings(r.stderr)) if r.install_ok else 0
        cls = "fail" if not r.install_ok else ("warn" if warn else "")
        nodes.append(
            f'<div class="node {cls}"><div class="dot"></div><div class="yr">{_esc(r.era)}</div>'
            f'<div class="pin2">{_esc(_pinned_versions(r))}</div></div>'
        )
        if i < len(results) - 1:
            nxt = results[i + 1]
            drift = (
                r.install_ok and nxt.install_ok
                and (_maybe_normalize(r.stdout, normalize) != _maybe_normalize(nxt.stdout, normalize)
                     or _maybe_normalize(r.stderr, normalize) != _maybe_normalize(nxt.stderr, normalize)
                     or r.exit_code != nxt.exit_code)
            )
            label = "<span>drift</span>" if drift else ""
            nodes.append(f'<div class="link {"drift" if drift else ""}">{label}</div>')
    return '<div class="timeline">' + "".join(nodes) + "</div>"


def _side_by_side(before: str, after: str) -> str:
    a_lines, b_lines = before.splitlines(), after.splitlines()
    rows = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a_lines, b_lines).get_opcodes():
        if tag == "equal":
            rows += [f"<tr><td>{_esc(x)}</td><td>{_esc(x)}</td></tr>" for x in a_lines[i1:i2]]
        elif tag == "delete":
            rows += [f'<tr class="del"><td>{_esc(x)}</td><td></td></tr>' for x in a_lines[i1:i2]]
        elif tag == "insert":
            rows += [f'<tr class="add"><td></td><td>{_esc(x)}</td></tr>' for x in b_lines[j1:j2]]
        else:  # replace: pair lines up, leftovers become del/add
            pairs = max(i2 - i1, j2 - j1)
            for k in range(pairs):
                left = a_lines[i1 + k] if i1 + k < i2 else ""
                right = b_lines[j1 + k] if j1 + k < j2 else ""
                rows.append(f'<tr class="chg"><td>{_esc(left)}</td><td>{_esc(right)}</td></tr>')
    return '<table class="sbs">' + "".join(rows) + "</table>"


def _era_cards(results: list[EraResult]) -> str:
    cards = []
    for r in results:
        if r.install_ok:
            exit_s = "timeout" if r.timed_out else str(r.exit_code)
            warnings = str(len(parse_warnings(r.stderr)))
        else:
            exit_s, warnings = "—", "—"
        fail_badge = ' <span class="badge fail">INSTALL FAILED</span>' if not r.install_ok else ""
        cards.append(
            f'<div class="card"><div class="era">{_esc(r.era)}{fail_badge}</div>'
            f'<div class="pin">{_esc(_pinned_versions(r))}</div>'
            f'<div class="row"><span>Exit code</span><b>{_esc(exit_s)}</b></div>'
            f'<div class="row"><span>Warnings</span><b>{warnings}</b></div>'
            f'<div class="row"><span>Stdout</span><b>{len(r.stdout.splitlines())} lines</b></div>'
            f'<div class="row"><span>Stderr</span><b>{len(r.stderr.splitlines())} lines</b></div>'
            f'<div class="row"><span>Time</span><b>{r.duration_s}s</b></div></div>'
        )
    return '<div class="cards">' + "".join(cards) + "</div>"


def _warnings_section(results: list[EraResult]) -> str:
    per_era = [(r.era, parse_warnings(r.stderr) if r.install_ok else []) for r in results]
    if not any(w for _, w in per_era):
        return "<h2 id=\"warnings\">Warnings</h2><p class='sub'>No warnings captured in stderr.</p>"
    items = []
    for era, warnings in per_era:
        if not warnings:
            items.append(f"<li><b>{_esc(era)}</b>: no warnings</li>")
            continue
        counts = Counter(c for c, _ in warnings)
        by_cat = ", ".join(f"{c} x{n}" for c, n in sorted(counts.items()))
        items.append(f"<li><b>{_esc(era)}</b>: {len(warnings)} warning(s) ({_esc(by_cat)})</li>")
        seen = set()
        for category, message in warnings:
            key = _warning_key(category, message)
            if key in seen:
                continue
            seen.add(key)
            short = message if len(message) <= 200 else message[:197] + "..."
            items.append(f'<li><span class="cat">{_esc(category)}</span> {_esc(short)}</li>')
    for (era_a, wa), (era_b, wb) in zip(per_era, per_era[1:]):
        keys_a = {_warning_key(c, m) for c, m in wa}
        keys_b = {_warning_key(c, m) for c, m in wb}
        for category, message in sorted(keys_b - keys_a):
            items.append(
                f'<li><span class="badge new">NEW in {_esc(era_b)}</span> '
                f'<span class="cat">{_esc(category)}</span> {_esc(message[:200])}</li>'
            )
        for category, message in sorted(keys_a - keys_b):
            items.append(
                f'<li><span class="badge gone">GONE in {_esc(era_b)}</span> '
                f'<span class="cat">{_esc(category)}</span> {_esc(message[:200])}</li>'
            )
    return "<h2 id=\"warnings\">Warnings</h2><ul class='warn'>" + "".join(items) + "</ul>"


def _coloured_diff(diff: str) -> str:
    lines = []
    for line in diff.splitlines():
        cls = "meta"
        if line.startswith(("+++", "---")):
            cls = "hdr"
        elif line.startswith("@@"):
            cls = "meta"
        elif line.startswith("+"):
            cls = "add"
        elif line.startswith("-"):
            cls = "del"
        lines.append(f'<span class="{cls}">{_esc(line)}</span>')
    return "<pre>" + "\n".join(lines) + "</pre>"


def _diffs_section(results: list[EraResult], normalize: bool) -> str:
    if len(results) < 2:
        return "<h2>Diffs</h2><p class='sub'>Only one era ran — nothing to diff.</p>"
    parts = ["<h2 id=\"diffs\">Diffs (consecutive eras)</h2>",
             '<div class="toolbar"><button id="btn-unified" class="on">Unified</button>'
             '<button id="btn-sbs">Side by side</button></div>']
    identical: list[str] = []
    for a, b in zip(results, results[1:]):
        if not (a.install_ok and b.install_ok):
            failed = a.era if not a.install_ok else b.era
            parts.append(
                f'<p class="skipped">{_esc(a.era)} → {_esc(b.era)}: skipped (install failed in {_esc(failed)})</p>'
            )
            continue
        for stream in ("stdout", "stderr"):
            text_a = _maybe_normalize(getattr(a, stream), normalize)
            text_b = _maybe_normalize(getattr(b, stream), normalize)
            if text_a == text_b:
                identical.append(f"{stream} {a.era} → {b.era}")
                continue
            parts.append(f'<div class="diff-head">{stream}: {_esc(a.era)} → {_esc(b.era)}</div>')
            parts.append('<div class="view-unified">'
                         + _coloured_diff(_unified_diff(text_a, text_b, a.era, b.era, stream)) + "</div>")
            parts.append('<div class="view-sbs" hidden>' + _side_by_side(text_a, text_b) + "</div>")
    if identical:
        parts.append(f'<p class="identical">Identical: {_esc(", ".join(identical))}</p>')
    return "".join(parts)


def _outputs_section(results: list[EraResult]) -> str:
    parts = ["<h2 id=\"output\">Raw output per era</h2>"]
    for r in results:
        if not r.install_ok:
            parts.append(
                f"<details><summary>{_esc(r.era)} — install error</summary>"
                f"<pre>{_esc(r.install_error)}</pre></details>"
            )
            continue
        parts.append(
            f"<details><summary>{_esc(r.era)} stdout</summary><pre>{_esc(r.stdout) or '(empty)'}</pre></details>"
        )
        if r.stderr.strip():
            parts.append(
                f"<details><summary>{_esc(r.era)} stderr</summary><pre>{_esc(r.stderr)}</pre></details>"
            )
    return "".join(parts)


def render_html(results: list[EraResult], snippet: str, eras_file: str, normalize: bool = False) -> str:
    """Standalone HTML report (inline CSS, no scripts, no external assets)."""
    kind, verdict = _verdict(results, normalize)
    exceptions, stats = _exceptions(results, normalize)
    exception_items = "".join(f"<li>{_esc(e)}</li>" for e in exceptions)
    exceptions_html = (
        f"<h2>What changed</h2><ul class='warn'>{exception_items}</ul>" if exceptions else ""
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>dep-time-machine report — {_esc(Path(snippet).name)}</title>
<style>{_CSS}</style>
</head>
<body>
<nav><span class="brand">dep-time-machine</span>
<button id="btn-theme" style="background:none;border:0;color:#9aa3c0;font-weight:600;cursor:pointer">Light</button><a href="#eras">Eras</a><a href="#warnings">Warnings</a><a href="#diffs">Diffs</a><a href="#output">Output</a></nav>
<main>
<h1>dep-time-machine</h1>
<p class="sub">Same code. Different dependency eras. Snippet <code>{_esc(snippet)}</code> · Eras <code>{_esc(eras_file)}</code></p>
<div class="verdict {kind}">{_esc(verdict)}</div>
{_timeline(results, normalize)}
{_kpi_strip(stats)}
{exceptions_html}
<h2 id="eras">Eras</h2>
{_era_cards(results)}
{_warnings_section(results)}
{_diffs_section(results, normalize)}
{_outputs_section(results)}
<footer>Generated by <a href="https://pypi.org/project/dep-time-machine/">dep-time-machine</a> — actually executed, not guessed.</footer>
<div class="toolbar"><button id="btn-copy">Copy: uvx dep-time-machine run …</button></div>
</main>
{_SCRIPT}
</body>
</html>
"""


def write_html_report(
    results: list[EraResult], path: str | Path, snippet: str, eras_file: str, normalize: bool = False
) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_html(results, snippet, eras_file, normalize=normalize), encoding="utf-8")
    return path

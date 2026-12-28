"""Bisect: find the exact release where behaviour changed.

Given a snippet, a package, and a good/bad version pair, binary-search
the releases in between (from the PyPI JSON API), running the snippet
under each candidate with the venv cache. Behaviour identity is
normalized stdout + stderr + exit code.
"""

from __future__ import annotations

import json
import urllib.request
from pathlib import Path

from .diffing import normalize_text
from .runner import Era, run_era


def _version_key(v: str) -> tuple:
    parts = []
    for chunk in v.replace("-", ".").split("."):
        parts.append((0, int(chunk)) if chunk.isdigit() else (1, chunk))
    return tuple(parts)


def fetch_versions(package: str) -> list[str]:
    """All stable releases of a package on PyPI, oldest first."""
    url = f"https://pypi.org/pypi/{package}/json"
    with urllib.request.urlopen(url, timeout=30) as resp:
        data = json.load(resp)
    versions = []
    for v, files in data["releases"].items():
        if not files:
            continue
        if any(tag in v for tag in ("a", "b", "rc", "dev", "post")) and not v[-1].isdigit():
            continue
        if any(x in v for x in ("a", "b", "rc", ".dev")):
            # skip pre-releases like 1.0a1 / 2.0rc1 (but keep e.g. 1.0.1)
            if not all(c.isdigit() or c == "." for c in v):
                continue
        versions.append(v)
    return sorted(versions, key=_version_key)


def _behaviour(result, include_stderr: bool = False) -> tuple:
    # Default identity is stdout + exit code. stderr is opt-in because
    # interpreter-interaction warnings (old library code calling APIs
    # the host Python deprecated) otherwise masquerade as drift.
    base = (normalize_text(result.stdout), result.exit_code)
    if include_stderr:
        return base + (normalize_text(result.stderr),)
    return base


def bisect_drift(
    snippet: str | Path,
    package: str,
    good: str,
    bad: str,
    *,
    extra_pins: list[str] | None = None,
    timeout: float = 60.0,
    cache_dir: str | Path | None = None,
    include_stderr: bool = False,
    log=print,
) -> dict:
    """Binary-search releases between ``good`` (old behaviour) and
    ``bad`` (new behaviour). Returns a result dict; raises ValueError
    if the endpoints do not actually differ or versions are unknown.
    """
    extra = list(extra_pins or [])
    versions = fetch_versions(package)
    if good not in versions:
        raise ValueError(f"{package}=={good} not found on PyPI")
    if bad not in versions:
        raise ValueError(f"{package}=={bad} not found on PyPI")
    lo, hi = versions.index(good), versions.index(bad)
    if lo >= hi:
        raise ValueError("--from must be older than --to")
    candidates = versions[lo:hi + 1]

    def run(version: str):
        era = Era(name=version.replace(".", "_"), packages=[f"{package}=={version}", *extra])
        return run_era(era, snippet, timeout=timeout, cache_dir=cache_dir)

    good_result = run(good)
    if not good_result.install_ok:
        raise ValueError(f"install failed for {package}=={good}: {good_result.install_error}")
    bad_result = run(bad)
    if not bad_result.install_ok:
        raise ValueError(f"install failed for {package}=={bad}: {bad_result.install_error}")
    good_behaviour = _behaviour(good_result, include_stderr)
    if good_behaviour == _behaviour(bad_result, include_stderr):
        raise ValueError(f"no behaviour difference between {good} and {bad}; nothing to bisect")

    log(f"bisecting {package} {good}..{bad}: {len(candidates)} releases")
    # Invariant: candidates[a] behaves like good, candidates[b] differs.
    a, b = 0, len(candidates) - 1
    tested = {good: "good", bad: "bad"}
    while b - a > 1:
        mid = (a + b) // 2
        version = candidates[mid]
        result = run(version)
        if not result.install_ok:
            log(f"  {version}: install failed, treating as bad boundary")
            tested[version] = "install-failed"
            b = mid
            continue
        same = _behaviour(result, include_stderr) == good_behaviour
        tested[version] = "good" if same else "bad"
        log(f"  {version}: {'same as ' + good if same else 'changed'}")
        if same:
            a = mid
        else:
            b = mid
    first_bad = candidates[b]
    log(f"first changed release: {package}=={first_bad} (previous: {candidates[a]})")
    return {
        "package": package,
        "good": good,
        "bad": bad,
        "first_bad": first_bad,
        "last_good": candidates[a],
        "releases_in_range": len(candidates),
        "tested": tested,
    }

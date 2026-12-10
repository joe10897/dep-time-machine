"""Run one Python snippet in an isolated venv per era and capture what happened.

An "era" is a named set of pinned packages, e.g. ``{"name": "2021",
"packages": ["pydantic==1.10.13"]}``. For each era we:

1. create a fresh venv (``python -m venv``) in a temp dir,
2. ``pip install`` the era's pins (quiet, with a timeout),
3. run the snippet with the venv's interpreter, capturing stdout,
   stderr, exit code and wall time,
4. record the exact installed versions (``pip list --format=json``).

No Docker, no network beyond pip. Stdlib only.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path


@dataclass
class Era:
    """One dependency era: a name and the packages pinned for it."""

    name: str
    packages: list[str] = field(default_factory=list)
    label: str = ""

    @property
    def display(self) -> str:
        return f"{self.name} ({self.label})" if self.label else self.name


@dataclass
class EraResult:
    """Everything one era's run produced."""

    era: str
    packages_requested: list[str]
    stdout: str = ""
    stderr: str = ""
    exit_code: int | None = None
    duration_s: float = 0.0
    installed: dict[str, str] = field(default_factory=dict)
    install_ok: bool = False
    install_error: str = ""
    timed_out: bool = False
    venv_path: str = ""

    def to_dict(self) -> dict:
        return asdict(self)


def load_eras(path: str | Path) -> list[Era]:
    """Load eras from a JSON or TOML file.

    JSON shape: ``{"eras": [{"name": "2021", "packages": [...]}, ...]}``
    or a bare list of era objects. TOML shape: ``[[eras]]`` tables with
    the same keys. ``label`` is an optional human-readable note.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"eras file not found: {path}")
    if path.suffix == ".toml":
        import tomllib

        data = tomllib.loads(path.read_text())
    elif path.suffix == ".json":
        data = json.loads(path.read_text())
    else:
        raise ValueError(f"unsupported eras file (use .json or .toml): {path}")
    raw = data["eras"] if isinstance(data, dict) else data
    eras = [Era(name=e["name"], packages=list(e.get("packages", [])), label=e.get("label", "")) for e in raw]
    if not eras:
        raise ValueError(f"no eras defined in {path}")
    if len({e.name for e in eras}) != len(eras):
        raise ValueError("era names must be unique")
    return eras


def _venv_python(venv: Path) -> Path:
    return venv / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")


def _run(cmd: list[str], timeout: float) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)


def run_era(
    era: Era,
    snippet: str | Path,
    *,
    timeout: float = 60.0,
    install_timeout: float = 300.0,
    workdir: str | Path | None = None,
    keep_venv: bool = False,
) -> EraResult:
    """Run ``snippet`` under ``era``'s pinned packages. Returns an EraResult.

    The venv lives in a temp dir and is deleted afterwards unless
    ``keep_venv`` is set (handy for debugging a failed install).
    """
    snippet = Path(snippet)
    if not snippet.exists():
        raise FileNotFoundError(f"snippet not found: {snippet}")
    result = EraResult(era=era.display, packages_requested=list(era.packages))
    base = Path(workdir) if workdir else Path(tempfile.mkdtemp(prefix="deptime-"))
    venv = base / f"venv-{era.name}"
    result.venv_path = str(venv)
    try:
        # 1. Fresh venv for this era.
        proc = _run([sys.executable, "-m", "venv", str(venv)], timeout=120)
        if proc.returncode != 0:
            result.install_error = f"venv creation failed:\n{proc.stderr or proc.stdout}"
            return result
        python = _venv_python(venv)
        if not python.exists():
            result.install_error = f"venv python not found at {python}"
            return result

        # 2. Install the era's pins.
        if era.packages:
            try:
                proc = _run(
                    [str(python), "-m", "pip", "install", "-q", "--disable-pip-version-check", *era.packages],
                    timeout=install_timeout,
                )
            except subprocess.TimeoutExpired:
                result.install_error = f"pip install timed out after {install_timeout}s"
                return result
            if proc.returncode != 0:
                result.install_error = f"pip install failed:\n{proc.stderr or proc.stdout}"
                return result
        result.install_ok = True

        # 3. Record exactly what got installed.
        try:
            proc = _run([str(python), "-m", "pip", "list", "--format=json"], timeout=60)
            if proc.returncode == 0:
                result.installed = {p["name"]: p["version"] for p in json.loads(proc.stdout)}
        except (subprocess.TimeoutExpired, json.JSONDecodeError):
            pass  # installed versions are nice-to-have, not fatal

        # 4. Run the snippet, capturing everything.
        start = time.monotonic()
        try:
            proc = _run([str(python), str(snippet.resolve())], timeout=timeout)
            result.stdout, result.stderr, result.exit_code = proc.stdout, proc.stderr, proc.returncode
        except subprocess.TimeoutExpired as exc:
            result.timed_out = True
            result.stdout = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
            result.stderr = (exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")) or (
                f"snippet timed out after {timeout}s"
            )
        result.duration_s = round(time.monotonic() - start, 2)
        return result
    finally:
        if not keep_venv:
            shutil.rmtree(base, ignore_errors=True)


def run_all(
    eras: list[Era],
    snippet: str | Path,
    *,
    timeout: float = 60.0,
    install_timeout: float = 300.0,
    keep_venvs: bool = False,
) -> list[EraResult]:
    """Run the snippet under every era, in order. Failures are recorded, not raised."""
    return [
        run_era(era, snippet, timeout=timeout, install_timeout=install_timeout, keep_venv=keep_venvs)
        for era in eras
    ]

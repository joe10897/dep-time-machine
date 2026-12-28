"""Run one Python snippet in an isolated venv per era and capture what happened.

An "era" is a named set of pinned packages, e.g. ``{"name": "2021",
"packages": ["pydantic==1.10.13"]}``. For each era we:

1. create a fresh venv (``python -m venv``) in a temp dir,
2. ``pip install`` the era's pins (quiet, with a timeout),
3. run the snippet with the venv's interpreter, capturing stdout,
   stderr, exit code and wall time,
4. record the exact installed versions (``pip list --format=json``).

Snippets run with ``-W default`` so deprecation warnings from library
internals are shown instead of being hidden by Python's default warning
filters, and with UTF-8 output encoding regardless of the host locale.

No Docker, no network beyond pip. Stdlib only.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path

# Era names become directory names, so keep them to a safe alphabet:
# no path separators, no "..", no leading dot or dash.
_ERA_NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
_ERA_KEYS = {"name", "packages", "label", "python"}


@dataclass
class Era:
    """One dependency era: a name and the packages pinned for it."""

    name: str
    packages: list[str] = field(default_factory=list)
    label: str = ""
    python: str = ""  # e.g. "3.11"; empty = host interpreter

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
    cached: bool = False
    venv_path: str = ""

    def to_dict(self) -> dict:
        # venv_path is a local temp path; keep it out of shared reports.
        data = asdict(self)
        data.pop("venv_path", None)
        return data


def _validate_era(raw: object, index: int, path: Path) -> Era:
    where = f"era #{index + 1} in {path}"
    if not isinstance(raw, dict):
        raise ValueError(f"{where}: each era must be an object/table, got {type(raw).__name__}")
    unknown = set(raw) - _ERA_KEYS
    if unknown:
        raise ValueError(f"{where}: unknown key(s) {sorted(unknown)} (allowed: {sorted(_ERA_KEYS)})")
    name = raw.get("name")
    if not isinstance(name, str) or not name:
        raise ValueError(f"{where}: 'name' is required and must be a non-empty string")
    if not _ERA_NAME_RE.match(name) or ".." in name:
        raise ValueError(
            f"{where}: era name {name!r} is not allowed; use letters, digits, '.', '_' or '-' "
            "(no path separators), starting with a letter or digit"
        )
    packages = raw.get("packages", [])
    if isinstance(packages, str) or not isinstance(packages, (list, tuple)):
        raise ValueError(f"{where} ({name}): 'packages' must be a list of strings, e.g. [\"pydantic==1.10.13\"]")
    for pkg in packages:
        if not isinstance(pkg, str) or not pkg.strip():
            raise ValueError(f"{where} ({name}): each package must be a non-empty string, got {pkg!r}")
    label = raw.get("label", "")
    if not isinstance(label, str):
        raise ValueError(f"{where} ({name}): 'label' must be a string")
    python = raw.get("python", "")
    if not isinstance(python, str) or (python and not all(c.isdigit() or c == "." for c in python)):
        raise ValueError(f"{where} ({name}): 'python' must look like '3.11', got {python!r}")
    return Era(name=name, packages=list(packages), label=label, python=python)


def _parse_toml_fallback(text: str, path: Path) -> dict:
    """Minimal TOML reader for eras files on Python 3.10 (no tomllib).

    Supports exactly the documented shape: ``[[eras]]`` tables with
    string ``name``/``label`` values and a ``packages`` list of strings
    (single- or multi-line). Anything else raises a readable error
    pointing at JSON or Python 3.11+.
    """
    eras: list[dict] = []
    current: dict | None = None
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        i += 1
        if not line or line.startswith("#"):
            continue
        if line == "[[eras]]":
            current = {}
            eras.append(current)
            continue
        if current is None or "=" not in line:
            raise ValueError(f"invalid TOML in {path}: unsupported line {line!r} (use [[eras]] tables)")
        key, _, value = line.partition("=")
        key, value = key.strip(), value.strip()
        if value.startswith("[") and not value.endswith("]"):
            while i < len(lines) and not value.endswith("]"):
                value += " " + lines[i].strip()
                i += 1
        if value.startswith("["):
            value = re.sub(r",\s*]", "]", value)  # TOML allows trailing commas, JSON does not
        try:
            parsed = json.loads(value.replace("'", '"')) if value.startswith("[") else json.loads(value)
        except json.JSONDecodeError as exc:
            raise ValueError(f"invalid TOML in {path}: cannot parse {key} = {value!r}") from exc
        current[key] = parsed
    return {"eras": eras}


def load_eras(path: str | Path) -> list[Era]:
    """Load eras from a JSON or TOML file.

    JSON shape: ``{"eras": [{"name": "2021", "packages": [...]}, ...]}``
    or a bare list of era objects. TOML shape: ``[[eras]]`` tables with
    the same keys. ``label`` is an optional human-readable note.

    Raises ``ValueError`` with a readable message for malformed files,
    so callers can show it instead of a traceback.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"eras file not found: {path}")
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".toml":
        try:
            import tomllib
        except ModuleNotFoundError:  # Python 3.10
            data = _parse_toml_fallback(text, path)
        else:
            try:
                data = tomllib.loads(text)
            except tomllib.TOMLDecodeError as exc:
                raise ValueError(f"invalid TOML in {path}: {exc}") from exc
    elif path.suffix == ".json":
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            raise ValueError(f"invalid JSON in {path}: {exc}") from exc
    else:
        raise ValueError(f"unsupported eras file (use .json or .toml): {path}")
    if isinstance(data, dict):
        if "eras" not in data:
            raise ValueError(f"{path}: expected a top-level 'eras' list")
        raw = data["eras"]
    else:
        raw = data
    if not isinstance(raw, list):
        raise ValueError(f"{path}: 'eras' must be a list")
    eras = [_validate_era(e, i, path) for i, e in enumerate(raw)]
    if not eras:
        raise ValueError(f"no eras defined in {path}")
    if len({e.name for e in eras}) != len(eras):
        raise ValueError("era names must be unique")
    return eras


def _venv_python(venv: Path) -> Path:
    return venv / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")


def _run(
    cmd: list[str], timeout: float, env: dict[str, str] | None = None
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout, env=env
    )


def default_cache_dir() -> Path:
    """Where era venvs are cached between runs.

    ``DEPTIME_CACHE_DIR`` overrides; otherwise XDG cache or ~/.cache.
    """
    override = os.environ.get("DEPTIME_CACHE_DIR")
    if override:
        return Path(override)
    xdg = os.environ.get("XDG_CACHE_HOME")
    base = Path(xdg) if xdg else Path.home() / ".cache"
    return base / "dep-time-machine" / "venvs"


def _find_python(version: str) -> str | None:
    """Locate a pythonX.Y interpreter: PATH first, then uv-managed."""
    import shutil

    if not version:
        return sys.executable
    found = shutil.which(f"python{version}")
    if found:
        return found
    uv = shutil.which("uv")
    if uv:
        proc = subprocess.run([uv, "python", "find", version], capture_output=True, text=True, timeout=60)
        if proc.returncode == 0 and proc.stdout.strip():
            return proc.stdout.strip()
    return None


def _cache_key(packages: list[str], python: str = "") -> str:
    """Identity of an era environment: interpreter + exact pins."""
    material = "\n".join([f"python {python or f'{sys.version_info.major}.{sys.version_info.minor}'}", *sorted(packages)])
    return hashlib.sha256(material.encode()).hexdigest()[:16]


def _cached_venv(cache_dir: Path, packages: list[str], python: str = "") -> Path | None:
    venv = cache_dir / _cache_key(packages, python)
    marker = venv / ".deptime-complete.json"
    if marker.exists() and _venv_python(venv).exists():
        return venv
    return None


def run_era(
    era: Era,
    snippet: str | Path,
    *,
    timeout: float = 60.0,
    install_timeout: float = 300.0,
    workdir: str | Path | None = None,
    keep_venv: bool = False,
    cache_dir: str | Path | None = None,
    use_cache: bool = True,
    capture_result: bool = False,
) -> EraResult:
    """Run ``snippet`` under ``era``'s pinned packages. Returns an EraResult.

    The venv lives in a temp dir and is deleted afterwards unless
    ``keep_venv`` is set (handy for debugging a failed install).
    Failures are recorded in the result, not raised.
    """
    snippet = Path(snippet)
    if not snippet.exists():
        raise FileNotFoundError(f"snippet not found: {snippet}")
    result = EraResult(era=era.display, packages_requested=list(era.packages))
    cache_path = Path(cache_dir) if cache_dir else default_cache_dir()
    if use_cache and not workdir:
        hit = _cached_venv(cache_path, era.packages, era.python)
        if hit is not None:
            result.cached = True
            return _run_snippet_in_venv(result, hit, snippet, timeout=timeout, capture_result=capture_result)
    base = Path(workdir) if workdir else Path(tempfile.mkdtemp(prefix="deptime-"))
    venv = base / f"venv-{era.name}"
    # Era names are validated in load_eras, but Era can also be built
    # directly in code; refuse anything that escapes the temp dir.
    if venv.resolve().parent != base.resolve():
        result.install_error = f"unsafe era name: {era.name!r}"
        if not keep_venv and not workdir:
            shutil.rmtree(base, ignore_errors=True)
        return result
    result.venv_path = str(venv)
    try:
        # 1. Fresh venv for this era.
        try:
            interpreter = _find_python(era.python)
            if interpreter is None:
                result.install_error = (
                    f"python{era.python} not found on PATH and uv is unavailable; "
                    f"install Python {era.python} or uv (uv python install {era.python})"
                )
                return result
            proc = _run([interpreter, "-m", "venv", str(venv)], timeout=120)
        except subprocess.TimeoutExpired:
            result.install_error = "venv creation timed out after 120s"
            return result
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

        # 4. Park the built venv in the cache so the next run with the
        # same pins skips venv creation and pip install entirely.
        if use_cache and not workdir and not keep_venv:
            try:
                cache_path.mkdir(parents=True, exist_ok=True)
                dest = cache_path / _cache_key(era.packages, era.python)
                if not dest.exists():
                    shutil.move(str(venv), str(dest))
                    (dest / ".deptime-complete.json").write_text(
                        json.dumps({"packages": era.packages, "installed": result.installed}), encoding="utf-8"
                    )
                    venv = dest
                    python = _venv_python(venv)
                    result.venv_path = str(venv)
            except OSError:
                pass  # caching is an optimisation; never fail the run for it

        # 5. Run the snippet.
        return _run_snippet_in_venv(result, venv, snippet, timeout=timeout, python=python, capture_result=capture_result)
    finally:
        if not keep_venv:
            shutil.rmtree(base, ignore_errors=True)


_RESULT_WRAPPER = '''
import runpy, sys
ns = runpy.run_path(sys.argv[1], run_name="__main__")
if "RESULT" in ns:
    print("__DEPTIME_RESULT__", repr(ns["RESULT"]))
'''


def _run_snippet_in_venv(
    result: EraResult, venv: Path, snippet: Path, *, timeout: float,
    python: Path | None = None, capture_result: bool = False,
) -> EraResult:
    """Run the snippet in an already-built venv and fill in the result.

    -W default surfaces deprecation warnings Python would otherwise
    hide; UTF-8 output keeps Chinese/emoji intact on any locale.
    """
    python = python or _venv_python(venv)
    result.venv_path = str(venv)
    result.install_ok = True
    if result.cached and not result.installed:
        marker = venv / ".deptime-complete.json"
        try:
            result.installed = json.loads(marker.read_text(encoding="utf-8")).get("installed", {})
        except (OSError, json.JSONDecodeError):
            pass
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}
    cmd = [str(python), "-W", "default", str(snippet.resolve())]
    wrapper = None
    if capture_result:
        fd, wrapper = tempfile.mkstemp(suffix=".py", prefix="deptime-wrapper-")
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(_RESULT_WRAPPER)
        cmd = [str(python), "-W", "default", wrapper, str(snippet.resolve())]
    start = time.monotonic()
    try:
        proc = _run(cmd, timeout=timeout, env=env)
        result.stdout, result.stderr, result.exit_code = proc.stdout, proc.stderr, proc.returncode
    except subprocess.TimeoutExpired as exc:
        result.timed_out = True
        result.stdout = exc.stdout.decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        result.stderr = (
            exc.stderr.decode("utf-8", "replace") if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        ) or (f"snippet timed out after {timeout}s")
    result.duration_s = round(time.monotonic() - start, 2)
    if wrapper:
        try:
            os.unlink(wrapper)
        except OSError:
            pass
    return result


def run_all(
    eras: list[Era],
    snippet: str | Path,
    *,
    timeout: float = 60.0,
    install_timeout: float = 300.0,
    keep_venvs: bool = False,
    cache_dir: str | Path | None = None,
    use_cache: bool = True,
    jobs: int = 1,
    capture_result: bool = False,
) -> list[EraResult]:
    """Run the snippet under every era, in era order. Failures are
    recorded, not raised. ``jobs > 1`` runs eras in parallel threads
    (subprocess-bound work); result order is preserved."""
    def one(era: Era) -> EraResult:
        return run_era(
            era, snippet, timeout=timeout, install_timeout=install_timeout,
            keep_venv=keep_venvs, cache_dir=cache_dir, use_cache=use_cache,
            capture_result=capture_result,
        )
    if jobs <= 1 or len(eras) <= 1:
        return [one(era) for era in eras]
    from concurrent.futures import ThreadPoolExecutor

    with ThreadPoolExecutor(max_workers=min(jobs, len(eras))) as pool:
        return list(pool.map(one, eras))

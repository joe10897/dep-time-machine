#!/usr/bin/env python3
"""RQ4: does static public-API change predict behavioral drift?

For each pilot package and era, import the top-level module inside the
era's cached dep-time-machine venv (building it via the normal cache
path if missing) and record its public names (``dir()`` minus private
names). Then diff consecutive eras: names added / removed.

Behavioral drift per era pair is taken from the pilot reports
(research/pilot-<pkg>.md stdout/stderr diffs, interpreter-confound
warnings excluded, as in research/README.md).

Output: JSON to stdout (and research/rq4-static-api-diff.json).
Stdlib only. Run from the repo root:

    PYTHONPATH=src python3 research/static_api_diff.py
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from deptime.runner import Era, _cached_venv, _venv_python, default_cache_dir, run_era  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PROBES = ROOT / "research" / "probes"

# package -> (top-level import name, eras file, behavioral drift per era pair)
# Drift flags: True = probe stdout/stderr changed (confound warnings
# excluded), False = identical, None = era not measurable (install
# failure / crash on host interpreter).
PACKAGES = {
    "pydantic": ("pydantic", ROOT / "examples" / "eras.json", [True, True]),
    "requests": ("requests", PROBES / "eras_requests.json", [False, False]),
    "click": ("click", PROBES / "eras_click.json", [False, True]),
    "flask": ("flask", PROBES / "eras_flask.json", [True, False]),
    "httpx": ("httpx", PROBES / "eras_httpx.json", [True, True]),
    "rich": ("rich", PROBES / "eras_rich.json", [False, False]),
    "typer": ("typer", PROBES / "eras_typer.json", [True, True]),
    "sqlalchemy": ("sqlalchemy", PROBES / "eras_sqlalchemy.json", [False, False]),
    "pytest": ("pytest", PROBES / "eras_pytest.json", [True, True]),
    "urllib3": ("urllib3", PROBES / "eras_urllib3.json", [False, True]),
    "pyyaml": ("yaml", PROBES / "eras_pyyaml.json", [None, False]),
    "numpy": ("numpy", PROBES / "eras_numpy.json", [True, True]),
    "pandas": ("pandas", PROBES / "eras_pandas.json", [False, True]),
    "django": ("django", PROBES / "eras_django.json", [False, False]),
    "fastapi": ("fastapi", PROBES / "eras_fastapi.json", [True, False]),
    "redis": ("redis", PROBES / "eras_redis.json", [True, True]),
    "boto3": ("boto3", PROBES / "eras_boto3.json", [False, False]),
    "openai": ("openai", PROBES / "eras_openai.json", [True, True]),
    "langchain-core": ("langchain_core", PROBES / "eras_langchain-core.json", [True, True]),
    "celery": ("celery", PROBES / "eras_celery.json", [None, False]),
    "pillow": ("PIL", PROBES / "eras_pillow.json", [True, True]),
}

DUMP_SNIPPET = """
import importlib, json, sys
mod = importlib.import_module(sys.argv[1])
names = sorted(n for n in dir(mod) if not n.startswith("_"))
print(json.dumps(names))
"""


def era_python(packages: list[str], tmp_snippet: Path) -> Path | None:
    """Return the era venv's python, building+caching it if needed."""
    cache = default_cache_dir()
    hit = _cached_venv(cache, packages)
    if hit is not None:
        return _venv_python(hit)
    # Build through the normal runner so the venv lands in the cache.
    result = run_era(Era(name="rq4", packages=packages), tmp_snippet, timeout=30)
    if not result.install_ok:
        return None
    hit = _cached_venv(cache, packages)
    return _venv_python(hit) if hit else None


def public_names(python: Path, module: str) -> list[str] | None:
    proc = subprocess.run(
        [str(python), "-c", DUMP_SNIPPET, module],
        capture_output=True, text=True, timeout=120,
    )
    if proc.returncode != 0:
        print(f"  import failed: {proc.stderr.strip().splitlines()[-1:]}", file=sys.stderr)
        return None
    return json.loads(proc.stdout.strip().splitlines()[-1])


def main() -> int:
    tmp_snippet = ROOT / "research" / ".rq4-noop.py"
    tmp_snippet.write_text("pass\n")
    out = {}
    try:
        for pkg, (module, eras_file, drift) in PACKAGES.items():
            eras = json.loads(eras_file.read_text())["eras"]
            print(f"{pkg}: {len(eras)} eras", file=sys.stderr)
            surfaces = []
            for era in eras:
                python = era_python(era["packages"], tmp_snippet)
                names = public_names(python, module) if python else None
                surfaces.append(names)
                print(f"  {era['name']} {era['packages']}: "
                      f"{len(names) if names is not None else 'FAILED'} public names",
                      file=sys.stderr)
            pairs = []
            for i in range(len(eras) - 1):
                a, b = surfaces[i], surfaces[i + 1]
                if a is None or b is None:
                    pairs.append({"from": eras[i]["name"], "to": eras[i + 1]["name"],
                                  "added": None, "removed": None,
                                  "behavioral_drift": drift[i]})
                else:
                    pairs.append({
                        "from": eras[i]["name"], "to": eras[i + 1]["name"],
                        "added": sorted(set(b) - set(a)),
                        "removed": sorted(set(a) - set(b)),
                        "behavioral_drift": drift[i],
                    })
            out[pkg] = {"module": module,
                        "eras": [{"name": e["name"], "packages": e["packages"],
                                  "public_names": (len(s) if s is not None else None)}
                                 for e, s in zip(eras, surfaces)],
                        "pairs": pairs}
    finally:
        tmp_snippet.unlink(missing_ok=True)
    dest = ROOT / "research" / "rq4-static-api-diff.json"
    dest.write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Reproduce the Silent Drift pilot: run every probe across its eras.

Usage: python research/reproduce_all.py [--only click,httpx]
Requires dep-time-machine installed (pip install dep-time-machine) or
PYTHONPATH=src. Era venvs are cached, so re-runs are fast.
"""
import argparse, glob, os, subprocess, sys

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="", help="comma-separated package names")
    args = ap.parse_args()
    only = {s.strip() for s in args.only.split(",") if s.strip()}
    here = os.path.dirname(os.path.abspath(__file__))
    probes = sorted(glob.glob(os.path.join(here, "probes", "*_probe.py")))
    failures = []
    for probe in probes:
        pkg = os.path.basename(probe)[:-len("_probe.py")]
        if only and pkg not in only:
            continue
        eras = os.path.join(here, "probes", f"eras_{pkg}.json")
        if not os.path.exists(eras):
            print(f"skip {pkg}: no eras file"); continue
        report = os.path.join(here, f"pilot-{pkg}.md")
        print(f"=== {pkg} ===", flush=True)
        r = subprocess.run([sys.executable, "-m", "deptime", "run",
                            "--snippet", probe, "--eras", eras,
                            "--normalize", "--report", report, "-q"])
        if r.returncode != 0:
            failures.append(pkg)
    print("done." + (f" failures: {failures}" if failures else " all probes ran."))
    return 1 if failures else 0

if __name__ == "__main__":
    raise SystemExit(main())

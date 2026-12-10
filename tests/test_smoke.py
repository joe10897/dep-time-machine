"""Smoke tests for dep-time-machine (stdlib only, no network, no venvs)."""

import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from deptime.diffing import diff_section, render_text, summary_table
from deptime.runner import Era, EraResult, load_eras


def test_load_eras_json():
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "eras.json"
        p.write_text(json.dumps({"eras": [{"name": "2021", "packages": ["pydantic==1.10.13"]}]}))
        eras = load_eras(p)
        assert len(eras) == 1 and eras[0].name == "2021" and eras[0].packages == ["pydantic==1.10.13"]


def test_load_eras_toml():
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "eras.toml"
        p.write_text('[[eras]]\nname = "2024"\npackages = ["pydantic==2.11.0"]\n')
        eras = load_eras(p)
        assert len(eras) == 1 and eras[0].name == "2024"


def test_load_three_eras():
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "eras.json"
        p.write_text(json.dumps({"eras": [
            {"name": "2021", "packages": ["pydantic==1.10.13"]},
            {"name": "2024", "packages": ["pydantic==2.11.0"]},
            {"name": "2026", "packages": ["pydantic==2.14.4"]},
        ]}))
        eras = load_eras(p)
        assert [e.name for e in eras] == ["2021", "2024", "2026"]
        assert eras[2].packages == ["pydantic==2.14.4"]


def test_diff_three_eras():
    a = EraResult(era="2021", packages_requested=[], stdout="value is not a valid integer\n", exit_code=0)
    b = EraResult(era="2024", packages_requested=[], stdout="Input should be a valid integer\n", exit_code=0)
    c = EraResult(era="2026", packages_requested=[], stdout="Input should be a valid integer\n", exit_code=0)
    diff = diff_section([a, b, c])
    assert "2021" in diff and "2024" in diff and "2026" in diff
    assert "identical" in diff  # 2024 -> 2026 stdout is identical in this fixture


def test_diff_detects_change():
    a = EraResult(era="2021", packages_requested=[], stdout="value is not a valid integer\n", exit_code=0)
    b = EraResult(era="2024", packages_requested=[], stdout="Input should be a valid integer\n", exit_code=0)
    diff = diff_section([a, b])
    assert "-value is not a valid integer" in diff
    assert "+Input should be a valid integer" in diff


def test_diff_identical():
    a = EraResult(era="2021", packages_requested=[], stdout="same\n", exit_code=0)
    b = EraResult(era="2024", packages_requested=[], stdout="same\n", exit_code=0)
    assert "identical" in diff_section([a, b])


def test_summary_table():
    a = EraResult(era="2021", packages_requested=["pydantic==1.10.13"], stdout="x\n", exit_code=0, installed={"pydantic": "1.10.13"})
    table = summary_table([a])
    assert "2021" in table and "pydantic==1.10.13" in table


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"PASS {name}")
    print("all smoke tests passed")

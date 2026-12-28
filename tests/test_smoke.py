"""Smoke tests for dep-time-machine (stdlib only, no network, no venvs)."""

import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from deptime.diffing import (
    diff_section,
    has_drift,
    normalize_text,
    parse_warnings,
    render_text,
    summary_table,
    warnings_summary,
)
from deptime.runner import Era, EraResult, _cache_key, _cached_venv, _parse_toml_fallback, load_eras


def _load(payload):
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / 'eras.json'
        path.write_text(payload if isinstance(payload, str) else json.dumps(payload))
        return load_eras(path)


def _assert_value_error(payload, needle):
    try:
        _load(payload)
    except ValueError as exc:
        assert needle in str(exc), f'{needle!r} not in {exc}'
    else:
        raise AssertionError(f'expected ValueError for {payload!r}')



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
    a = EraResult(era="2021", packages_requested=[], stdout="value is not a valid integer\n", exit_code=0, install_ok=True)
    b = EraResult(era="2024", packages_requested=[], stdout="Input should be a valid integer\n", exit_code=0, install_ok=True)
    c = EraResult(era="2026", packages_requested=[], stdout="Input should be a valid integer\n", exit_code=0, install_ok=True)
    diff = diff_section([a, b, c])
    assert "2021" in diff and "2024" in diff and "2026" in diff
    assert "identical" in diff  # 2024 -> 2026 stdout is identical in this fixture


def test_diff_detects_change():
    a = EraResult(era="2021", packages_requested=[], stdout="value is not a valid integer\n", exit_code=0, install_ok=True)
    b = EraResult(era="2024", packages_requested=[], stdout="Input should be a valid integer\n", exit_code=0, install_ok=True)
    diff = diff_section([a, b])
    assert "-value is not a valid integer" in diff
    assert "+Input should be a valid integer" in diff


def test_diff_identical():
    a = EraResult(era="2021", packages_requested=[], stdout="same\n", exit_code=0, install_ok=True)
    b = EraResult(era="2024", packages_requested=[], stdout="same\n", exit_code=0, install_ok=True)
    assert "identical" in diff_section([a, b])


def test_summary_table():
    a = EraResult(era="2021", packages_requested=["pydantic==1.10.13"], stdout="x\n", exit_code=0, installed={"pydantic": "1.10.13"})
    table = summary_table([a])
    assert "2021" in table and "pydantic==1.10.13" in table


def test_load_eras_validation():
    _assert_value_error({"eras": [{"packages": ["pydantic==1"]}]}, "'name' is required")
    _assert_value_error({"foo": []}, "top-level 'eras'")
    _assert_value_error({"eras": [{"name": "2021", "packages": "pydantic==1.10.13"}]}, "must be a list")
    _assert_value_error({"eras": [{"name": "2021", "packages": [123]}]}, "non-empty string")
    _assert_value_error({"eras": [{"name": "../evil", "packages": []}]}, "is not allowed")
    _assert_value_error({"eras": [{"name": "a/b", "packages": []}]}, "is not allowed")
    _assert_value_error({"eras": [{"name": "2021", "package": []}]}, "unknown key")
    _assert_value_error({"eras": [{"name": "2021", "label": 3}]}, "'label' must be a string")
    _assert_value_error("not json", "invalid JSON")
    _assert_value_error({"eras": []}, "no eras defined")


def test_pinned_versions_specs():
    cases = [
        ("pydantic[email]==2.11.0", {"pydantic": "2.11.0"}, "pydantic==2.11.0"),
        ("pydantic<3", {"pydantic": "2.11.0"}, "pydantic==2.11.0"),
        ("pydantic!=2.0", {"pydantic": "2.11.0"}, "pydantic==2.11.0"),
        ("Django>=4,<5", {"Django": "4.2"}, "Django==4.2"),
        ("pydantic-settings==2.5.2", {"pydantic_settings": "2.5.2"}, "pydantic-settings==2.5.2"),
    ]
    for spec, installed, expected in cases:
        r = EraResult(era="x", packages_requested=[spec], installed=installed, install_ok=True)
        assert expected in summary_table([r]), (spec, summary_table([r]))


def test_markdown_fence_survives_backticks():
    r = EraResult(
        era="2021", packages_requested=[], stdout="before\n```\ninside\n```\nafter\n",
        exit_code=0, install_ok=True,
    )
    text = render_text([r])
    assert "````\nbefore" in text and "after\n````" in text


def test_install_failed_not_diffed():
    a = EraResult(era="2021", packages_requested=[], stdout="ok\n", exit_code=0, install_ok=True)
    b = EraResult(era="2024", packages_requested=[], stdout="", exit_code=None,
                  install_ok=False, install_error="pip failed")
    diff = diff_section([a, b])
    assert "skipped (install failed in 2024)" in diff
    assert "-ok" not in diff
    assert has_drift([a, b]) is False  # install failure is reported separately


def test_parse_warnings():
    stderr = (
        "/home/x/demo.py:42: PydanticDeprecatedSince20: The `dict` method is deprecated. "
        "See https://errors.pydantic.dev/2.11/migration/\n"
        "  user.dict()\n"
        "/tmp/deptime-a/venv-2024/lib/pydantic/_config.py:373: UserWarning: Valid config keys have changed in V2:\n"
        "* 'orm_mode' has been renamed to 'from_attributes'\n"
    )
    warnings = parse_warnings(stderr)
    assert [c for c, _ in warnings] == ["PydanticDeprecatedSince20", "UserWarning"]


def test_warnings_summary_new_and_gone():
    a = EraResult(era="2021", packages_requested=[], stderr="", exit_code=0, install_ok=True)
    b = EraResult(
        era="2024", packages_requested=[], exit_code=0, install_ok=True,
        stderr="/x/demo.py:1: DeprecationWarning: old thing. See https://example.com/2.11/guide/\n",
    )
    c = EraResult(
        era="2026", packages_requested=[], exit_code=0, install_ok=True,
        stderr="/x/demo.py:1: DeprecationWarning: old thing. See https://example.com/2.14/guide/\n",
    )
    summary = warnings_summary([a, b, c])
    assert "2021: no warnings" in summary
    assert "2024: 1 warning(s) (DeprecationWarning x1)" in summary
    assert "New in 2024: DeprecationWarning" in summary
    # Same warning with a different doc-link version is not new/gone in 2026.
    assert "New in 2026" not in summary and "Gone in 2026" not in summary
    assert "Warnings" in summary_table([b])


def test_normalize_and_drift():
    a = EraResult(
        era="2024", packages_requested=[], exit_code=0, install_ok=True,
        stderr="/home/alice/demo.py:42: DeprecationWarning: x. See https://errors.pydantic.dev/2.11/migration/\n",
    )
    b = EraResult(
        era="2026", packages_requested=[], exit_code=0, install_ok=True,
        stderr="/home/bob/demo.py:42: DeprecationWarning: x. See https://errors.pydantic.dev/2.14/migration/\n",
    )
    assert has_drift([a, b]) is True
    assert has_drift([a, b], normalize=True) is False
    assert "identical" in diff_section([a, b], normalize=True)
    assert normalize_text("at 0x7f1234567890") == "at 0x..."


def test_result_dict_hides_venv_path():
    r = EraResult(era="2021", packages_requested=[], venv_path="/tmp/deptime-x/venv-2021")
    assert "venv_path" not in r.to_dict()


def test_toml_fallback_for_python310():
    # Python 3.10 has no tomllib; the fallback must parse the documented shape.
    text = '[[eras]]\nname = "2021"\nlabel = "pydantic v1"\npackages = [\n  "pydantic==1.10.13",\n]\n'
    data = _parse_toml_fallback(text, Path("eras.toml"))
    assert data == {"eras": [{"name": "2021", "label": "pydantic v1", "packages": ["pydantic==1.10.13"]}]}


def test_html_report_escapes_and_colours():
    from deptime.htmlreport import render_html
    a = EraResult(era="2021" , packages_requested=["pydantic==1.10.13"],
                  installed={"pydantic": "1.10.13"}, install_ok=True, install_error="",
                  exit_code=0, stdout="hello <script>alert(1)</script>\n", stderr="", duration_s=0.1)
    b = EraResult(era="2024" , packages_requested=["pydantic==2.11.0"],
                  installed={"pydantic": "2.11.0"}, install_ok=True, install_error="",
                  exit_code=0, stdout="hello world\n",
                  stderr="x.py:1: UserWarning: something changed\n", duration_s=0.2)
    page = render_html([a, b], "demo.py", "eras.json")
    assert "<script>alert(1)</script>" not in page  # escaped, never raw
    assert "&lt;script&gt;" in page
    assert "Behaviour drift detected" in page
    assert 'class="add"' in page and 'class="del"' in page
    assert "NEW in 2024" in page and "UserWarning" in page
    assert page.startswith("<!DOCTYPE html>")


def test_venv_cache_key_and_hit():
    # Same pins in any order -> same key; different pins -> different key.
    assert _cache_key(["a==1", "b==2"]) == _cache_key(["b==2", "a==1"])
    assert _cache_key(["a==1"]) != _cache_key(["a==2"])
    with tempfile.TemporaryDirectory() as d:
        cache = Path(d)
        assert _cached_venv(cache, ["a==1"]) is None  # empty cache misses
        venv = cache / _cache_key(["a==1"])
        (venv / "bin").mkdir(parents=True)
        (venv / "bin" / "python").write_text("")
        assert _cached_venv(cache, ["a==1"]) is None  # no marker -> not complete
        (venv / ".deptime-complete.json").write_text("{}")
        assert _cached_venv(cache, ["a==1"]) == venv


def test_bisect_version_key_and_behaviour():
    from deptime.bisect import _behaviour, _version_key
    assert sorted(["8.10.0", "8.9.0", "8.10.1"], key=_version_key) == ["8.9.0", "8.10.0", "8.10.1"]
    r = EraResult(era="x", packages_requested=[], stdout="a", stderr="warn", exit_code=0)
    r2 = EraResult(era="y", packages_requested=[], stdout="a", stderr="", exit_code=0)
    assert _behaviour(r) == _behaviour(r2)  # stderr ignored by default
    assert _behaviour(r, True) != _behaviour(r2, True)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"PASS {name}")
    print("all smoke tests passed")

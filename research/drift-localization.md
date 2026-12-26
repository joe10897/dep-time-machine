# Drift localization (bisect)

Each known drift from the 13-package pilot was localized by running the
existing probe under every intermediate release (97 era runs total:
click 14, httpx 20, pytest 43, flask 20), then checking that version's
changelog / release notes for whether the change was documented.

Method: one eras JSON per package with one era per release, run with
`dep-time-machine run --normalize --json`; the relevant probe line was
compared across consecutive versions. Flask eras pin era-appropriate
Werkzeug (2.0→2.0.3, 2.1→2.1.2, 2.2→2.2.3, 2.3→2.3.7, 3.0→3.0.3).
All 97 runs installed and exited 0.

| Package | Change | Exact version introduced | Documented in changelog? |
| --- | --- | --- | --- |
| click | Unknown-option error gained quotes: `No such option: --nope Did you mean --name?` → `No such option '--nope'. Did you mean '--name'?` | **8.4.0** (8.3.3 old, 8.4.0 new) | **No** — the 8.4.0 changelog has no entry mentioning the `NoSuchOption` message format; nearest entries are `NoSuchCommand` suggestions and gettext marking. [Click changes](https://click.palletsprojects.com/en/stable/changes/) |
| httpx | Query space encoding `q=a+b%26c` → `q=a%20b%26c` | **0.24.0** (0.23.3 old, 0.24.0 new) | **Yes, explicitly** — "Query parameter encoding switches from using + for spaces … to instead using %20 for spaces" (#2543). [httpx CHANGELOG](https://github.com/encode/httpx/blob/HEAD/CHANGELOG.md) |
| httpx | Query space encoding flipped back `q=a%20b%26c` → `q=a+b%26c` | **0.28.0** (0.27.2 old, 0.28.0 new; not 0.29.0) | **Partly** — 0.28.0 notes only "Review URL percent escape sets, based on WHATWG spec. (#3371, #3373)"; the space-encoding reversal itself is not spelled out. [httpx CHANGELOG](https://github.com/encode/httpx/blob/HEAD/CHANGELOG.md) |
| pytest | `raises(match=...)` mismatch: `Regex pattern 'nope' does not match 'bad value'.` → multiline `Regex pattern did not match. / Regex: 'nope' / Input: 'bad value'` | **7.2.0** (7.1.3 old, 7.2.0 new) | **Yes** — #8508 "enhance match comparison for `ExceptionInfo.match` as returned by `pytest.raises`", listed under 7.2.0 improvements. [pytest changelog](https://pytest.org/en/stable/changelog.html) |
| pytest | Mismatch labels renamed: `Regex:` / `Input:` → `Expected regex:` / `Actual message:` | **9.0.0** (8.4.2 old, 9.0.0 new) | **Yes** — #13859 "Clarify the error message for `pytest.raises()` when a regex `match` fails", in 9.0.0 release notes. [pytest 9.0.0 release](https://github.com/pytest-dev/pytest/releases/tag/9.0.0) |
| flask | Redirect `Location` absolute → relative: `302 http://localhost/` → `302 /` | **2.1.0** (2.0.3 old, 2.1.0 new) | **Yes** — Flask 2.1.0 changelog: "From Werkzeug, for redirect responses the `Location` header URL will remain relative, and exclude the scheme and domain, by default." The underlying change is Werkzeug 2.1.0 disabling `Response.autocorrect_location_header` by default. [Flask 2.1.x CHANGES](https://raw.githubusercontent.com/pallets/flask/2.1.x/CHANGES.rst) |

## Notes

- **Silent ≠ undocumented, and documented ≠ warned.** None of these six
  changes was preceded by a deprecation warning in the earlier era, yet
  four of six are documented in changelogs (one only vaguely). The
  click 8.4.0 quote change appears in no changelog entry we could find.
- **Version-type pattern:** all six landed in minor/major releases
  (8.4.0, 0.24.0, 0.28.0, 7.2.0, 9.0.0, 2.1.0), none in a patch release
  in this sample.
- **Transitive attribution (flask):** because Flask eras pin matching
  Werkzeug, the localized boundary is the Flask 2.1.0 / Werkzeug 2.1.x
  pair; the behavior change itself lives in Werkzeug
  (`autocorrect_location_header` default). A user pinning only Flask
  would see the drift whenever Werkzeug crossed 2.1.
- **httpx flip-flop:** space encoding changed twice in four years
  (0.24.0 to `%20`, 0.28.0 back to `+`), so code asserting exact query
  strings broke on both upgrades — and the second reversal is only
  covered by a vague changelog line.

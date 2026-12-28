# Changelog documentation audit (remaining drifts)

Extends `drift-localization.md` (click, httpx ×2, pytest ×2, flask —
6 drifts) to every remaining drift in the 21-package pilot table.
Method: bisect with the existing probes across intermediate releases
(venv cache), then check that version's official changelog / release
notes. "Documented" = the entry names the behavior change;
"vague" = a related entry exists but does not spell out the observable
change; "no" = no entry found.

| Package | Change | Version introduced | Documented? | Source / quote |
| --- | --- | --- | --- | --- |
| pydantic | Validation messages, `from_orm`/`orm_mode` removed, `BaseSettings` moved | **2.0.0** (major; boundary known, not bisected) | **Yes** | Migration guide: "`BaseSettings` has moved to `pydantic-settings`"; "`from_orm` … deprecated; use `model_validate` with `from_attributes=True`". [pydantic.dev](https://pydantic.dev/docs/validation/2.0/get-started/migration/) |
| typer | Help/error switched to Rich panels | **0.6.0** (verified: `typer[all]` 0.5.0 plain, 0.6.0 panels) | **Yes** | "This release adds deep integrations with Rich… If Rich is available, it will be used to show `--help`, validation errors…" [Typer release notes](https://typer.tiangolo.com/release-notes/) |
| typer | Unknown-option suggestion `Did you mean --name?` → `(Possible options: --name)` | **0.26.0** (0.25.1 old, 0.26.0 new) | **Vague** | 0.26.0 notes only: "Vendor Click and streamline Typer's functionality" — the suggestion-format change is not named. [Typer release notes](https://typer.tiangolo.com/release-notes/) |
| typer | Help type names `TEXT`/`INTEGER` → `<str>`/`<int>` | **0.27.0** (0.26.0 old, 0.27.0 new) | **Vague** | 0.27.0 breaking change listed only as "Update metavar printing" — new type names not spelled out. [Typer release notes](https://typer.tiangolo.com/release-notes/) |
| typer | Bad-value wording `'notanint' is not a valid integer` → pydantic `Input should be a valid integer…` | **0.29.0** (0.28.0 old wording family, 0.29.0 new) | **Vague** | "Use Pydantic for parameter validation… Some validation error messages, help text, and usage output have changed." [Typer release notes](https://typer.tiangolo.com/release-notes/) |
| urllib3 | `LocationParseError` message `Failed to parse: http://[invalid` → `'[invalid' is not a valid host or port` | **2.8.0** (2.7.0 old, 2.8.0 new) | **Vague** | 2.8.0: "Fixed URL parsing to more strictly enforce RFC 3986 host syntax…" — error-message change not mentioned. [urllib3 changelog](https://urllib3.readthedocs.io/en/2.8.0/changelog.html) |
| numpy | NEP 50 promotion (int8 + Python int → `OverflowError`), scalar repr `np.int8(-128)` | **2.0.0** (1.26.4 old, 2.0.0 new) | **Yes** | 2.0 notes highlight NEP 50 adoption and migration guide; scalar repr is NEP 51. [NumPy 2.0 notes](https://numpy.org/doc/stable/release/2.0.0-notes.html) |
| numpy | `int(np.array([7]))` deprecation → `TypeError` | **2.4.0** (2.3.5 warns, 2.4.0 raises; not 2.5) | **Yes** (and warned since 1.25) | "Conversion of an array with `ndim > 0` to a scalar was deprecated in NumPy 1.25. Now … raises `TypeError`." [NumPy 2.4 notes](https://numpy.org/doc/2.5/release/2.4.0-notes.html) |
| pandas | String dtype default `object` → `str` | **3.0.0** (whatsnew boundary; probe run blocked by transient disk-full, not re-verified by execution) | **Yes** | "Starting with pandas 3.0, a dedicated string data type is enabled by default… inferring columns … as the new `str` data type." [pandas whatsnew](https://pandas.pydata.org/pandas-docs/version/3.0/whatsnew/v3.0.0.html) |
| fastapi | 422 error shape (pydantic v1 → v2 shapes) | **0.100.0** + pydantic 2.0 (inherited; boundary known) | **Vague** | 0.100.0 notes announce Pydantic v2 support; the 422 body shape change itself is not spelled out. [FastAPI release notes](https://fastapi.tiangolo.com/release-notes/) |
| redis | Pool cap default `2147483648` → `100` | **8.0.0** (7.4.0 old, 8.0.0 new; 15 versions run) | **Yes** | 8.0.0 notes: "connection pools default to `max_connections=100`" under updated connection defaults. [redis-py docs](https://github.com/redis/redis-py/blob/master/docs/connections.rst) |
| openai | Missing-key message → `Missing credentials. Please pass an api_key, workload_identity, admin_api_key…` | **2.34.0** (2.33.0 old, 2.34.0 new) | **Vague** | 2.34.0 entries cover admin-key auth ("support admin api key auth") but not the new error message or empty-key tightening. [openai-python v2.34.0](https://github.com/openai/openai-python/releases/tag/v2.34.0) |
| openai | `ChatCompletion.model_dump()` gained `moderation` (by 3.0.0) and `metadata` (by 3.76.1) | 3.0.0 / not localized | **Vague** | Generated-API field additions ride under generic "api: update types" entries; exact `metadata` version not bisected (hundreds of releases, low value). |
| langchain-core | `JsonOutputParser` invalid JSON: returns raw string → raises `OutputParserException` | **0.1.5** (0.1.4 old, 0.1.5 new — a patch release) | **No** | No changelog entry found for the behavior flip; langchain-core releases of that era are commit lists without behavior notes. |
| pillow | Default font bitmap `ImageFont` → FreeType, `textlength("Hello")` 30 → 25.0 | **10.1.0** (10.0.1 old, 10.1.0 new) | **Yes** | "Now, if FreeType support is available, a version of Aileron Regular is loaded…" [Pillow 10.1.0 notes](https://pillow.readthedocs.io/en/stable/releasenotes/10.1.0.html) |

## Summary counts

This audit: 15 drift rows — **7 documented, 7 vague, 1 undocumented**.

Combined with the 6 drifts in `drift-localization.md`
(4 documented, 1 vague, 1 undocumented): **21 localized drifts total —
11 documented, 8 vague, 2 undocumented.**

## Notes / honesty bounds

- **Patch-release drift exists:** langchain-core 0.1.5 flipped parser
  error semantics in a patch release with no changelog entry — the
  first patch-level drift in the study, breaking the earlier
  "all minor/major" pattern from the 6-drift sample.
- **Vague is the modal failure mode**, not total silence: maintainers
  document the feature ("vendor Click", "update metavar printing",
  "admin api key auth") but not the observable message/default change
  downstream code asserts on.
- Typer localization is confounded by its click dependency: pre-0.26
  versions need era-appropriate click pins to run at all on modern
  click; boundaries above were verified with pins where needed.
- pandas 3.0.0 boundary is from the official whatsnew, not a probe
  run (install failed on transient disk-full; 143 GB free afterwards,
  re-run pending if exact execution evidence is required).
- openai `metadata` field version was not localized; `moderation`
  was present by 3.0.0.
- pydantic/fastapi boundaries are known major-version transitions,
  not bisected; both are inherited/announced migrations rather than
  silent drift in the strict sense.

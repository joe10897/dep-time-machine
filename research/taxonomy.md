# Drift taxonomy and labelling rules

Each localized drift gets exactly one primary type. Labelling is by
the observable change, not the maintainer's intent.

| Type | Rule | Examples |
| --- | --- | --- |
| error-message | Same failure, different message text/format | click quotes, pytest raises, urllib3 parse |
| default | A default value or default behaviour flipped | redis pool cap, pandas str dtype, flask redirect, httpx encoding |
| rendering | Human-facing rendering changed (help, fonts, panels) | typer Rich panels, pillow default font |
| parser-semantics | Input acceptance/rejection semantics changed | langchain-core JSON parser swallow → raise |
| removal | API/feature removed (usually after warning) | pandas applymap, numpy ndim>0 conversion |
| installability | Old release cannot install/run on modern interpreter | pyyaml 6.0, celery 5.2.3 on Python 3.12 |

## Silent / documented axes (independent of type)

- **Warned**: earlier era emitted a deprecation warning for that path.
- **Documented**: changelog/release notes state the observable change.
- **Vague**: changelog mentions the feature area but not the
  observable message/default change.
- **Undocumented**: no changelog entry found.

## Agreement protocol (to run)

Two labellers independently label all 21 localized drifts using the
rules above, blind to each other's labels. Report Cohen's kappa for
type and for documented/vague/undocumented. Disagreements resolved by
discussion and recorded here. Current labels in `results.csv` are
single-labeller and provisional.

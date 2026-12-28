# Related Work — Silent Drift

Verification status as of 2026-12-29. Every entry below was checked
against a primary or near-primary source (publisher page, arXiv,
Research Square, conference program, author homepage). Anything not
confirmed is marked UNVERIFIED and must not be cited until checked.

## Verification summary

| Work | Status | Source checked |
| --- | --- | --- |
| PyPI API Drift / VersionProbe (Gopalakrishna 2026) | VERIFIED (preprint) | Research Square DOI 10.21203/rs.3.rs-11503453/v1, posted 2026-10-27; PyPI project page |
| BBCFixer / BBCBench (Chen et al. 2026) | VERIFIED (preprint) | arXiv:2610.09267, 2026-10-07 |
| POLLUX (Kalra et al. 2016) | VERIFIED | FSE 2016 program; DOI 10.1145/2950290.2950345; pp. 290–300 |
| Mostafa et al. 2017 (27.7% documented) | VERIFIED | ISSTA 2017 program; DOI 10.1145/3092703.3092721; pp. 215–225; 27.7% figure as cited by Chen et al. 2026 |
| LLM SDK breaking changes (Maddula 2026) | VERIFIED (preprint) | Research Square DOI 10.21203/rs.3.rs-11603167/v1, posted 2026-11-04 |
| Raemaekers et al. 2014/2017 (semver, Maven) | VERIFIED | SCAM 2014, DOI 10.1109/SCAM.2014.30, pp. 215–224; JSS 2017, vol. 129, pp. 140–158 |
| Ochoa et al. 2022 (semver replication) | VERIFIED | Empirical Software Engineering 27:61, DOI 10.1007/s10664-021-10052-y; arXiv:2110.07889 |
| Kong et al. 2025 (npm breaking changes) | VERIFIED | ACM TOSEM 34(4), DOI 10.1145/3702991 |
| Rombaut et al. 2024 (Dependabot score) | VERIFIED (preprint) | arXiv:2403.09012, 2024-03-14; journal venue UNVERIFIED (was under review at TSE per author's 2022 thesis) |
| Di Lauro et al. 2022 (deprecation, OpenAPI) | VERIFIED venue/authors; DOI UNVERIFIED | ECSA 2022 research papers program |

Notes / corrections to earlier drafts:

- The "27.7% documented" figure is Mostafa et al. on **Java**
  libraries (126 behavioral backward incompatibilities, 15 libraries),
  not Python. Cite it as Java evidence; do not present it as a Python
  measurement.
- Kong et al. is TOSEM **2025** (34(4)), not 2024, though the arXiv
  version is 2024 (arXiv:2408.14431).
- PyPI API Drift and the LLM SDK study are both Research Square
  **preprints** (Oct/Nov 2026), not peer-reviewed. Say so when citing.
- BBCFixer is an arXiv preprint (Oct 2026), not yet peer-reviewed as
  far as we could verify.

## Related Work (draft)

### Static API change measurement

The largest recent record of Python API change is PyPI API Drift
(Gopalakrishna, 2026), a release-level dataset of the public APIs of
1,872 popular libraries (55,565 releases, 2021–October 2026) extracted
statically and import-free, with 210,535 deduplicated breaking changes
and a paired-snippet benchmark, VersionProbe. The author is explicit
that the record is high-precision and low-recall: in runtime audits,
recall over all runtime-visible changes was 16 of 99. That blind spot
is exactly the population this study measures. Where PyPI API Drift
records what signatures existed in each release, we execute the same
probe under pinned versions and record what the code *does* — output,
errors, warnings — including changes no signature diff can see, such
as a reworded error message or a flipped default. The two are
complementary, and RQ4 (whether static API change predicts behavioral
drift) is designed to be answered against their data. Their finding
that 13.4% of patch releases contain a breaking change also motivates
our per-release-type analysis.

Static measurement at ecosystem scale has a longer history in Java.
Raemaekers, van Deursen and Visser (2014; journal version 2017)
contrasted Maven Central version identifiers with binary
incompatibilities and found roughly a third of releases — minor and
major alike — introduced breaking changes, with deprecation tags
hardly used. Ochoa et al. (2022), in an external replication over
119,879 upgrades, revised the picture: 83.4% of upgrades comply with
semantic versioning, compliance has increased over time, and only
7.9% of clients are affected — yet 20.1% of non-major releases still
break. Both studies measure interface incompatibility from bytecode;
neither can observe a behavior change that leaves every signature
intact.

The closest Python analogue to our question is Maddula (2026), who
statically compared consecutive releases of 24 LLM libraries and 16
mature libraries (5,468 releases): LLM libraries broke their API in
35.5% of releases versus 21.7% for mature ones, most breaks arrived in
releases semantic versioning does not permit to break, and only 2.9%
of removed objects had been marked deprecated (8.5% for mature
libraries). That study quantifies how rarely removal is announced in
advance; we ask the same question about changes that remove nothing —
whether a deprecation warning or changelog entry preceded a behavioral
change — and find the warning mechanism essentially absent for
messages and defaults (11 of 14 drifting packages silent).

### Behavioral breaking changes

Behavioral backward incompatibilities — interface intact, runtime
behavior changed — were characterized empirically by Mostafa,
Rodriguez and Wang (2017), who ran cross-version regression tests over
68 consecutive version pairs of 15 Java libraries and studied 126
real-world bug reports. They found 296 incompatibilities, the majority
not documented in API documents or release notes; the documented
fraction is 27.7% as cited by later work. Our study moves this
question to Python and from library test suites to purpose-built
probes, which lets us include error paths and defaults that library
tests may not assert on, and to measure silence directly (warnings
emitted by the earlier version) rather than only documentation.

In npm, Kong, Liu, Bao and Lo (2025) built a dataset of explicitly
documented breaking changes from 381 popular projects and found
"change behavior" to be the largest category at 68.1% of 1,519
categorized changes, ahead of removal (13.9%) and signature change
(8.8%); 19% of breaking changes could not be detected by regression
testing. Because their dataset starts from documented changes, it
bounds the documented population; our probe-based design instead
samples behavior first and checks documentation afterwards, which is
what makes the silent fraction estimable. The convergence is notable:
in npm the modal breaking change is behavioral, and in our Python
pilot the modal drift is an error message or a default.

### Differential execution

Executing the same code under two versions and diffing observable
effects is an established technique. POLLUX (Kalra et al., 2016)
drove application test cases through two versions of a library
*binary*, recorded concrete effects (memory writes, system calls),
and judged semantic similarity per API invocation, evaluating on 16
open-source library binaries with no false positives. BBCFixer (Chen
et al., 2026) applies differential execution to repair: it runs a
failing test under old and new library versions, ranks calls whose
return values differ to find a candidate root API, and filters the
library diff for an LLM agent, raising pass rates by up to 17% on
BBCBench, their benchmark of 100 behavioral breaks in Python and
JavaScript. Both use differential execution reactively — given a
failing application or test, decide or repair. We use it
proactively and measurably: fixed probes, pinned eras, and a drift
rate with a silent fraction, published as an open dataset others can
re-run with one command. Our instrument is deliberately smaller than
POLLUX (stdout/stderr/exit code/warnings rather than binary effects)
because the observable surface downstream code actually asserts on —
messages, rendering, defaults — is exactly that stream-level output.

### Deprecation and versioning practice

Whether maintainers warn before breaking is itself measured. Di
Lauro, Pautasso and Serbout (2022), studying 149,704 OpenAPI
descriptions, found deprecation is rarely followed by removal: only
5.2% of explicitly deprecated operations were ever removed, typically
within about two years when they were. Maddula (2026) found the
mirror image in Python: removals usually arrive *without* prior
deprecation (2.9% / 8.5% previously marked). Raemaekers et al. (2014)
likewise found deprecation tags hardly used in Maven. Our results
extend this line from removals to behavior: the deprecation-warning
mechanism, where it is applied (numpy/pandas removals in our pilot),
works; it is simply not applied to error messages, defaults, and
rendering, which is where most observed drift lives. Silent is not
the same as undocumented — of six drifts we localized to an exact
version, four were in changelogs — but a changelog entry is not a
signal any CI pipeline consumes, whereas a warning is. That gap is
the practical case for execution-based drift checks in CI, complementing
crowd-sourced update risk signals such as Dependabot's compatibility
score, whose coverage Rombaut, Cogo and Hassan (2024) found too sparse
to calculate for most updates.

### Positioning summary

Prior work measures interface change statically at scale
(Gopalakrishna 2026; Maddula 2026; Raemaekers et al. 2014; Ochoa et
al. 2022), characterizes behavioral incompatibility from tests and
bug reports (Mostafa et al. 2017; Kong et al. 2025), and uses
differential execution to judge or repair a known break (Kalra et al.
2016; Chen et al. 2026). Silent Drift differs in three ways: it is
**execution-based** rather than static, so it sees message/default/
rendering drift; it measures the **silent fraction** — drift with no
prior deprecation warning — as a first-class quantity; and its probes
are **open and re-runnable**, so every row of the results table is a
command, not a claim.

## BibTeX

```bibtex
@misc{gopalakrishna2026pypi,
  author       = {Pushkar Devanahalli Gopalakrishna},
  title        = {{PyPI API Drift}: A Release-Level Record of Public
                  {API} Changes in 1,872 Popular {Python} Libraries,
                  with a Checker and a Benchmark for Version-Aware
                  Code Generation},
  year         = {2026},
  howpublished = {Research Square preprint},
  doi          = {10.21203/rs.3.rs-11503453/v1},
  note         = {Posted 2026-10-27. Preprint, not peer-reviewed.}
}

@misc{chen2026broke,
  author        = {Juntao Chen and Tingting Bi and Yanlin Wang and
                   Patanamon Thongtanunam},
  title         = {Who Broke Me? Execution-Guided Repair of
                   Behavioral Dependency Breaks},
  year          = {2026},
  eprint        = {2610.09267},
  archivePrefix = {arXiv},
  primaryClass  = {cs.SE},
  note          = {BBCFixer and BBCBench. Preprint.}
}

@inproceedings{kalra2016pollux,
  author    = {Sukrit Kalra and Ayush Goel and Dhriti Khanna and
               Mohan Dhawan and Subodh Sharma and Rahul Purandare},
  title     = {{POLLUX}: Safely Upgrading Dependent Application
               Libraries},
  booktitle = {Proceedings of the 24th ACM SIGSOFT International
               Symposium on Foundations of Software Engineering
               (FSE)},
  pages     = {290--300},
  year      = {2016},
  doi       = {10.1145/2950290.2950345}
}

@inproceedings{mostafa2017behavioral,
  author    = {Shaikh Mostafa and Rodney Rodriguez and Xiaoyin Wang},
  title     = {Experience Paper: A Study on Behavioral Backward
               Incompatibilities of {Java} Software Libraries},
  booktitle = {Proceedings of the 26th ACM SIGSOFT International
               Symposium on Software Testing and Analysis (ISSTA)},
  pages     = {215--225},
  year      = {2017},
  doi       = {10.1145/3092703.3092721}
}

@misc{maddula2026llm,
  author       = {Revanth Krishna Maddula},
  title        = {Moving Fast and Breaking Clients? An Empirical Study
                  of {API} Breaking Changes in {Python} {LLM} {SDKs}
                  and Agent Frameworks},
  year         = {2026},
  howpublished = {Research Square preprint},
  doi          = {10.21203/rs.3.rs-11603167/v1},
  note         = {Posted 2026-11-04. Preprint, not peer-reviewed.}
}

@inproceedings{raemaekers2014semver,
  author    = {Steven Raemaekers and Arie van Deursen and Joost Visser},
  title     = {Semantic Versioning versus Breaking Changes: A Study
               of the {Maven} Repository},
  booktitle = {2014 IEEE 14th International Working Conference on
               Source Code Analysis and Manipulation (SCAM)},
  pages     = {215--224},
  year      = {2014},
  doi       = {10.1109/SCAM.2014.30},
  note      = {Journal version: Semantic Versioning and Impact of
               Breaking Changes in the Maven Repository, Journal of
               Systems and Software 129:140--158, 2017.}
}

@article{ochoa2022breaking,
  author  = {Lina Ochoa and Thomas Degueule and Jean-R{\'e}my Falleri
             and Jurgen Vinju},
  title   = {Breaking Bad? Semantic Versioning and Impact of Breaking
             Changes in {Maven} Central: An External and
             Differentiated Replication Study},
  journal = {Empirical Software Engineering},
  volume  = {27},
  number  = {3},
  pages   = {61},
  year    = {2022},
  doi     = {10.1007/s10664-021-10052-y}
}

@article{kong2025npm,
  author  = {Dezhen Kong and Jiakun Liu and Lingfeng Bao and David Lo},
  title   = {Towards Better Comprehension of Breaking Changes in the
             {NPM} Ecosystem},
  journal = {ACM Transactions on Software Engineering and Methodology},
  volume  = {34},
  number  = {4},
  year    = {2025},
  doi     = {10.1145/3702991}
}

@misc{rombaut2024dependabot,
  author        = {Benjamin Rombaut and Filipe R. Cogo and
                   Ahmed E. Hassan},
  title         = {Leveraging the Crowd for Dependency Management: An
                   Empirical Study on the {Dependabot} Compatibility
                   Score},
  year          = {2024},
  eprint        = {2403.09012},
  archivePrefix = {arXiv},
  primaryClass  = {cs.SE},
  note          = {Journal venue UNVERIFIED.}
}

@inproceedings{dilauro2022deprecate,
  author    = {Fabio Di Lauro and Cesare Pautasso and Souhaila Serbout},
  title     = {To Deprecate or to Simply Drop Operations? An Empirical
               Study on the Evolution of a Large {OpenAPI} Collection},
  booktitle = {European Conference on Software Architecture (ECSA)},
  year      = {2022},
  note      = {DOI and pages UNVERIFIED.}
}
```

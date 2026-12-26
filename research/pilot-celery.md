# dep-time-machine report

Snippet: `research/probes/celery_probe.py`  ·  Eras: `research/probes/eras_celery.json`

# dep-time-machine results

## Summary

Era               | Exit | Stdout   | Stderr  | Warnings | Time  | Installed    
----------------- | ---- | -------- | ------- | -------- | ----- | -------------
2021 (celery 5.2) | 0    | 28 lines | 2 lines | 1        | 1.38s | celery==5.2.3
2024 (celery 5.4) | 0    | 32 lines | 0 lines | 0        | 1.39s | celery==5.4.0
2026 (celery 5.7) | 0    | 32 lines | 0 lines | 0        | 1.18s | celery==5.7.0

## Warnings

- 2021 (celery 5.2): 1 warning(s) (DeprecationWarning x1)
  - DeprecationWarning: module 'sre_constants' is deprecated
- 2024 (celery 5.4): no warnings
- 2026 (celery 5.7): no warnings
- Gone in 2024 (celery 5.4): DeprecationWarning: module 'sre_constants' is deprecated

## 2021 (celery 5.2)

Exit code: 0  |  1.38s  |  celery==5.2.3

### stdout
```
broker_url: None
result_backend: None
task_serializer: json
accept_content: ['json']
task_always_eager: False
timezone: None
task_track_started: False
worker_prefetch_multiplier: 4
add name: probe.add
registered probe tasks: ['probe.add', 'probe.flaky']
add max_retries: 3
add acks_late: False
add rate_limit: None
add time_limit: None
flaky max_retries: 3
sig task: probe.add
sig args: (2, 3)
sig kwargs: {}
sig options: []
sig repr: probe.add(2, 3)
chain repr: probe.add(1, 2) | add(3)
group repr: group((probe.add(1, 2), add(3, 4)))
eager raises: AttributeError module 'pkgutil' has no attribute 'ImpImporter'
failed eager raises: AttributeError module 'pkgutil' has no attribute 'ImpImporter'
unknown task raises: NotRegistered 'probe.nope'
crontab minute/hour: [0] [8]
crontab */15 minutes: [0, 15, 30, 45]
crontab mon-fri days: [1, 2, 3, 4, 5]
```

### stderr
```
/home/hatch/.cache/dep-time-machine/venvs/e74613f6d74cdb94/lib/python3.12/site-packages/pkg_resources/_vendor/pyparsing.py:87: DeprecationWarning: module 'sre_constants' is deprecated
  import sre_constants
```

## 2024 (celery 5.4)

Exit code: 0  |  1.39s  |  celery==5.4.0

### stdout
```
broker_url: None
result_backend: None
task_serializer: json
accept_content: ['json']
task_always_eager: False
timezone: None
task_track_started: False
worker_prefetch_multiplier: 4
add name: probe.add
registered probe tasks: ['probe.add', 'probe.flaky']
add max_retries: 3
add acks_late: False
add rate_limit: None
add time_limit: None
flaky max_retries: 3
sig task: probe.add
sig args: (2, 3)
sig kwargs: {}
sig options: []
sig repr: probe.add(2, 3)
chain repr: probe.add(1, 2) | add(3)
group repr: group((probe.add(1, 2), add(3, 4)))
eager state: SUCCESS
eager result: 5
eager successful: True
failed state: FAILURE
failed result type: ValueError
failed successful: False
unknown task raises: NotRegistered 'probe.nope'
crontab minute/hour: [0] [8]
crontab */15 minutes: [0, 15, 30, 45]
crontab mon-fri days: [1, 2, 3, 4, 5]
```

## 2026 (celery 5.7)

Exit code: 0  |  1.18s  |  celery==5.7.0

### stdout
```
broker_url: None
result_backend: None
task_serializer: json
accept_content: ['json']
task_always_eager: False
timezone: None
task_track_started: False
worker_prefetch_multiplier: 4
add name: probe.add
registered probe tasks: ['probe.add', 'probe.flaky']
add max_retries: 3
add acks_late: False
add rate_limit: None
add time_limit: None
flaky max_retries: 3
sig task: probe.add
sig args: (2, 3)
sig kwargs: {}
sig options: []
sig repr: probe.add(2, 3)
chain repr: probe.add(1, 2) | add(3)
group repr: group((probe.add(1, 2), add(3, 4)))
eager state: SUCCESS
eager result: 5
eager successful: True
failed state: FAILURE
failed result type: ValueError
failed successful: False
unknown task raises: NotRegistered 'probe.nope'
crontab minute/hour: [0] [8]
crontab */15 minutes: [0, 15, 30, 45]
crontab mon-fri days: [1, 2, 3, 4, 5]
```

## Diffs (consecutive eras)

--- stdout: 2021 (celery 5.2) → 2024 (celery 5.4) ---
--- 2021 (celery 5.2) stdout
+++ 2024 (celery 5.4) stdout
@@ -20,8 +20,12 @@
 sig repr: probe.add(2, 3)
 chain repr: probe.add(1, 2) | add(3)
 group repr: group((probe.add(1, 2), add(3, 4)))
-eager raises: AttributeError module 'pkgutil' has no attribute 'ImpImporter'
-failed eager raises: AttributeError module 'pkgutil' has no attribute 'ImpImporter'
+eager state: SUCCESS
+eager result: 5
+eager successful: True
+failed state: FAILURE
+failed result type: ValueError
+failed successful: False
 unknown task raises: NotRegistered 'probe.nope'
 crontab minute/hour: [0] [8]
 crontab *<path> minutes: [0, 15, 30, 45]

--- stderr: 2021 (celery 5.2) → 2024 (celery 5.4) ---
--- 2021 (celery 5.2) stderr
+++ 2024 (celery 5.4) stderr
@@ -1,2 +0,0 @@
-<path>:87: DeprecationWarning: module 'sre_constants' is deprecated
-  import sre_constants

--- stdout: 2024 (celery 5.4) → 2026 (celery 5.7): identical ---

--- stderr: 2024 (celery 5.4) → 2026 (celery 5.7): identical ---

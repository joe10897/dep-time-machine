# dep-time-machine report

Snippet: `research/agent-experiment/tasks/pytest-raises-message//check.py`  ·  Eras: `research/agent-experiment/tasks/pytest-raises-message//eras.json`

# dep-time-machine results

## Summary

Era | Exit | Stdout  | Stderr  | Warnings | Time  | Installed    
--- | ---- | ------- | ------- | -------- | ----- | -------------
old | 0    | 1 lines | 0 lines | 0        | 0.38s | pytest==6.2.5
new | 1    | 0 lines | 5 lines | 0        | 0.32s | pytest==8.3.4

## Warnings

No warnings captured in stderr.

## old

Exit code: 0  |  0.38s  |  pytest==6.2.5

### stdout
```
PASS
```

## new

Exit code: 1  |  0.32s  |  pytest==8.3.4

### stdout
```

```

### stderr
```
Traceback (most recent call last):
  File "/home/hatch/workspace/proactivity/dep-time-machine/research/agent-experiment/tasks/pytest-raises-message/check.py", line 4, in <module>
    assert mismatch_pattern() == "nope", mismatch_pattern()
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: None
```

## Diffs (consecutive eras)

--- stdout: old → new ---
--- old stdout
+++ new stdout
@@ -1 +0,0 @@
-PASS

--- stderr: old → new ---
--- old stderr
+++ new stderr
@@ -0,0 +1,5 @@
+Traceback (most recent call last):
+  File "<path>/check.py", line 4, in <module>
+    assert mismatch_pattern() == "nope", mismatch_pattern()
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+AssertionError: None

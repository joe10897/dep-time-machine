# dep-time-machine report

Snippet: `research/agent-experiment/tasks/click-error-quotes//check.py`  ·  Eras: `research/agent-experiment/tasks/click-error-quotes//eras.json`

# dep-time-machine results

## Summary

Era | Exit | Stdout  | Stderr  | Warnings | Time  | Installed   
--- | ---- | ------- | ------- | -------- | ----- | ------------
old | 0    | 1 lines | 0 lines | 0        | 0.09s | click==8.1.7
new | 1    | 0 lines | 5 lines | 0        | 0.12s | click==8.5.1

## Warnings

No warnings captured in stderr.

## old

Exit code: 0  |  0.09s  |  click==8.1.7

### stdout
```
PASS
```

## new

Exit code: 1  |  0.12s  |  click==8.5.1

### stdout
```

```

### stderr
```
Traceback (most recent call last):
  File "/home/hatch/workspace/proactivity/dep-time-machine/research/agent-experiment/tasks/click-error-quotes/check.py", line 4, in <module>
    assert unknown_option_hint() == "unknown option, try --help", unknown_option_hint()
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: other error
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
+    assert unknown_option_hint() == "unknown option, try --help", unknown_option_hint()
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+AssertionError: other error

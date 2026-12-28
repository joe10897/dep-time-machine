# dep-time-machine report

Snippet: `research/agent-experiment/tasks/pillow-font-metrics//check.py`  ·  Eras: `research/agent-experiment/tasks/pillow-font-metrics//eras.json`

# dep-time-machine results

## Summary

Era | Exit | Stdout  | Stderr  | Warnings | Time  | Installed     
--- | ---- | ------- | ------- | -------- | ----- | --------------
old | 0    | 1 lines | 0 lines | 0        | 0.29s | pillow==10.0.0
new | 1    | 0 lines | 5 lines | 0        | 0.2s  | pillow==11.0.0

## Warnings

No warnings captured in stderr.

## old

Exit code: 0  |  0.29s  |  pillow==10.0.0

### stdout
```
PASS
```

## new

Exit code: 1  |  0.2s  |  pillow==11.0.0

### stdout
```

```

### stderr
```
Traceback (most recent call last):
  File "/home/hatch/workspace/proactivity/dep-time-machine/research/agent-experiment/tasks/pillow-font-metrics/check.py", line 5, in <module>
    assert 38 <= w <= 42, w
           ^^^^^^^^^^^^^
AssertionError: 35.0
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
+  File "<path>/check.py", line 5, in <module>
+    assert 38 <= w <= 42, w
+           ^^^^^^^^^^^^^
+AssertionError: 35.0

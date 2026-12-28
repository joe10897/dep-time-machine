# dep-time-machine report

Snippet: `research/agent-experiment/tasks/pandas-str-dtype//check.py`  ·  Eras: `research/agent-experiment/tasks/pandas-str-dtype//eras.json`

# dep-time-machine results

## Summary

Era | Exit | Stdout  | Stderr  | Warnings | Time | Installed    
--- | ---- | ------- | ------- | -------- | ---- | -------------
old | 0    | 1 lines | 0 lines | 0        | 1.6s | pandas==2.2.3
new | 1    | 0 lines | 5 lines | 0        | 1.6s | pandas==3.1.2

## Warnings

No warnings captured in stderr.

## old

Exit code: 0  |  1.6s  |  pandas==2.2.3

### stdout
```
PASS
```

## new

Exit code: 1  |  1.6s  |  pandas==3.1.2

### stdout
```

```

### stderr
```
Traceback (most recent call last):
  File "/home/hatch/workspace/proactivity/dep-time-machine/research/agent-experiment/tasks/pandas-str-dtype/check.py", line 6, in <module>
    assert string_columns(df) == ["name"], string_columns(df)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: []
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
+  File "<path>/check.py", line 6, in <module>
+    assert string_columns(df) == ["name"], string_columns(df)
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+AssertionError: []

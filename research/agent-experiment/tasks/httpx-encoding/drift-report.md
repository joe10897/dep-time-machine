# dep-time-machine report

Snippet: `research/agent-experiment/tasks/httpx-encoding//check.py`  ·  Eras: `research/agent-experiment/tasks/httpx-encoding//eras.json`

# dep-time-machine results

## Summary

Era | Exit | Stdout  | Stderr  | Warnings | Time  | Installed    
--- | ---- | ------- | ------- | -------- | ----- | -------------
old | 0    | 1 lines | 0 lines | 0        | 0.17s | httpx==0.27.2
new | 1    | 0 lines | 5 lines | 0        | 0.25s | httpx==0.29.0

## Warnings

No warnings captured in stderr.

## old

Exit code: 0  |  0.17s  |  httpx==0.27.2

### stdout
```
PASS
```

## new

Exit code: 1  |  0.25s  |  httpx==0.29.0

### stdout
```

```

### stderr
```
Traceback (most recent call last):
  File "/home/hatch/workspace/proactivity/dep-time-machine/research/agent-experiment/tasks/httpx-encoding/check.py", line 5, in <module>
    assert url == "https://example.com/search?q=a%20b%26c", url
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: https://example.com/search?q=a+b%26c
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
+    assert url == "https://example.com/search?q=a%20b%26c", url
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+AssertionError: https://example.com/search?q=a+b%26c

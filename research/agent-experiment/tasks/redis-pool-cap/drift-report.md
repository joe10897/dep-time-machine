# dep-time-machine report

Snippet: `research/agent-experiment/tasks/redis-pool-cap//check.py`  ·  Eras: `research/agent-experiment/tasks/redis-pool-cap//eras.json`

# dep-time-machine results

## Summary

Era | Exit | Stdout  | Stderr  | Warnings | Time  | Installed   
--- | ---- | ------- | ------- | -------- | ----- | ------------
old | 0    | 1 lines | 0 lines | 0        | 0.29s | redis==5.2.1
new | 1    | 0 lines | 5 lines | 0        | 0.38s | redis==8.2.1

## Warnings

No warnings captured in stderr.

## old

Exit code: 0  |  0.29s  |  redis==5.2.1

### stdout
```
PASS
```

## new

Exit code: 1  |  0.38s  |  redis==8.2.1

### stdout
```

```

### stderr
```
Traceback (most recent call last):
  File "/home/hatch/workspace/proactivity/dep-time-machine/research/agent-experiment/tasks/redis-pool-cap/check.py", line 5, in <module>
    assert pool.max_connections >= 1000, pool.max_connections
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 100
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
+    assert pool.max_connections >= 1000, pool.max_connections
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+AssertionError: 100

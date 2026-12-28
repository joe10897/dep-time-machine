# dep-time-machine report

Snippet: `research/agent-experiment/tasks/langchain-parser/check.py`  ·  Eras: `research/agent-experiment/tasks/langchain-parser/eras.json`

# dep-time-machine results

## Summary

Era | Exit | Stdout  | Stderr   | Warnings | Time  | Installed             
--- | ---- | ------- | -------- | -------- | ----- | ----------------------
old | 0    | 1 lines | 0 lines  | 0        | 0.53s | langchain-core==0.1.4 
new | 1    | 0 lines | 39 lines | 0        | 1.13s | langchain-core==0.3.28

## Warnings

No warnings captured in stderr.

## old

Exit code: 0  |  0.53s  |  langchain-core==0.1.4

### stdout
```
PASS
```

## new

Exit code: 1  |  1.13s  |  langchain-core==0.3.28

### stdout
```

```

### stderr
```
Traceback (most recent call last):
  File "/home/hatch/.cache/dep-time-machine/venvs/c9420e23ab59f1e6/lib/python3.12/site-packages/langchain_core/output_parsers/json.py", line 83, in parse_result
    return parse_json_markdown(text)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/hatch/.cache/dep-time-machine/venvs/c9420e23ab59f1e6/lib/python3.12/site-packages/langchain_core/utils/json.py", line 144, in parse_json_markdown
    return _parse_json(json_str, parser=parser)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/hatch/.cache/dep-time-machine/venvs/c9420e23ab59f1e6/lib/python3.12/site-packages/langchain_core/utils/json.py", line 160, in _parse_json
    return parser(json_str)
           ^^^^^^^^^^^^^^^^
  File "/home/hatch/.cache/dep-time-machine/venvs/c9420e23ab59f1e6/lib/python3.12/site-packages/langchain_core/utils/json.py", line 118, in parse_partial_json
    return json.loads(s, strict=strict)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/__init__.py", line 359, in loads
    return cls(**kw).decode(s)
           ^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/decoder.py", line 337, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/decoder.py", line 355, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/hatch/workspace/proactivity/dep-time-machine/research/agent-experiment/tasks/langchain-parser/check.py", line 5, in <module>
    assert parse_llm_output("not json at all") == {"raw": "not json at all"}, parse_llm_output("not json at all")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/hatch/workspace/proactivity/dep-time-machine/research/agent-experiment/tasks/langchain-parser/code.py", line 4, in parse_llm_output
    result = JsonOutputParser().parse(text)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/hatch/.cache/dep-time-machine/venvs/c9420e23ab59f1e6/lib/python3.12/site-packages/langchain_core/output_parsers/json.py", line 97, in parse
    return self.parse_result([Generation(text=text)])
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/hatch/.cache/dep-time-machine/venvs/c9420e23ab59f1e6/lib/python3.12/site-packages/langchain_core/output_parsers/json.py", line 86, in parse_result
    raise OutputParserException(msg, llm_output=text) from e
langchain_core.exceptions.OutputParserException: Invalid json output: not json at all
For troubleshooting, visit: https://python.langchain.com/docs/troubleshooting/errors/OUTPUT_PARSING_FAILURE 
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
@@ -0,0 +1,39 @@
+Traceback (most recent call last):
+  File "<path>/json.py", line 83, in parse_result
+    return parse_json_markdown(text)
+           ^^^^^^^^^^^^^^^^^^^^^^^^^
+  File "<path>/json.py", line 144, in parse_json_markdown
+    return _parse_json(json_str, parser=parser)
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+  File "<path>/json.py", line 160, in _parse_json
+    return parser(json_str)
+           ^^^^^^^^^^^^^^^^
+  File "<path>/json.py", line 118, in parse_partial_json
+    return json.loads(s, strict=strict)
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+  File "<path>/__init__.py", line 359, in loads
+    return cls(**kw).decode(s)
+           ^^^^^^^^^^^^^^^^^^^
+  File "<path>/decoder.py", line 337, in decode
+    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
+               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+  File "<path>/decoder.py", line 355, in raw_decode
+    raise JSONDecodeError("Expecting value", s, err.value) from None
+json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
+
+The above exception was the direct cause of the following exception:
+
+Traceback (most recent call last):
+  File "<path>/check.py", line 5, in <module>
+    assert parse_llm_output("not json at all") == {"raw": "not json at all"}, parse_llm_output("not json at all")
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+  File "<path>/code.py", line 4, in parse_llm_output
+    result = JsonOutputParser().parse(text)
+             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+  File "<path>/json.py", line 97, in parse
+    return self.parse_result([Generation(text=text)])
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+  File "<path>/json.py", line 86, in parse_result
+    raise OutputParserException(msg, llm_output=text) from e
+langchain_core.exceptions.OutputParserException: Invalid json output: not json at all
+For troubleshooting, visit: https://python.langchain.com/docs/troubleshooting/errors/OUTPUT_PARSING_FAILURE 

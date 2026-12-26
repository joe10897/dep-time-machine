# dep-time-machine report

Snippet: `research/probes/langchain-core_probe.py`  ·  Eras: `research/probes/eras_langchain-core.json`

# dep-time-machine results

## Summary

Era                                            | Exit | Stdout   | Stderr  | Warnings | Time  | Installed             
---------------------------------------------- | ---- | -------- | ------- | -------- | ----- | ----------------------
2023 (langchain-core 0.1 (first release year)) | 0    | 15 lines | 0 lines | 0        | 0.79s | langchain-core==0.1.4 
2024 (langchain-core 0.3)                      | 0    | 16 lines | 0 lines | 0        | 1.57s | langchain-core==0.3.28
2026 (langchain-core 1.9)                      | 0    | 16 lines | 0 lines | 0        | 1.34s | langchain-core==1.9.6 

## Warnings

No warnings captured in stderr.

## 2023 (langchain-core 0.1 (first release year))

Exit code: 0  |  0.79s  |  langchain-core==0.1.4

### stdout
```
template vars: ['age', 'name']
template format: 'Hello Ada, you are 36.'
missing var raises: KeyError 'age'
chat messages: [('system', 'You are helpful.'), ('human', '2+2?')]
message types: ['system', 'human', 'ai']
message dict keys: ['data', 'type']
message dict data keys: ['additional_kwargs', 'content', 'example', 'type']
str parser: 'answer'
str parser plain: 'plain'
json parser: {'a': 1, 'b': [2, 3]}
json parser fenced: {'a': 1}
json invalid: no error
chain invoke: 50
chain batch: [20, 30, 40]
pydantic parser raises: ImportError cannot import name 'PydanticOutputParser' from 'langchain_core.output_parsers' (/home/hatch/.cache/dep-time-machine/venv
```

## 2024 (langchain-core 0.3)

Exit code: 0  |  1.57s  |  langchain-core==0.3.28

### stdout
```
template vars: ['age', 'name']
template format: 'Hello Ada, you are 36.'
missing var raises: KeyError 'age'
chat messages: [('system', 'You are helpful.'), ('human', '2+2?')]
message types: ['system', 'human', 'ai']
message dict keys: ['data', 'type']
message dict data keys: ['additional_kwargs', 'content', 'example', 'id', 'name', 'response_metadata', 'type']
str parser: 'answer'
str parser plain: 'plain'
json parser: {'a': 1, 'b': [2, 3]}
json parser fenced: {'a': 1}
json invalid raises: OutputParserException Invalid json output: not json at all
chain invoke: 50
chain batch: [20, 30, 40]
pydantic instructions first line: The output should be formatted as a JSON instance that conforms to the JSON schema below.
pydantic instructions mentions setup: True
```

## 2026 (langchain-core 1.9)

Exit code: 0  |  1.34s  |  langchain-core==1.9.6

### stdout
```
template vars: ['age', 'name']
template format: 'Hello Ada, you are 36.'
missing var raises: KeyError 'age'
chat messages: [('system', 'You are helpful.'), ('human', '2+2?')]
message types: ['system', 'human', 'ai']
message dict keys: ['data', 'type']
message dict data keys: ['additional_kwargs', 'content', 'id', 'name', 'response_metadata', 'type']
str parser: 'answer'
str parser plain: 'plain'
json parser: {'a': 1, 'b': [2, 3]}
json parser fenced: {'a': 1}
json invalid raises: OutputParserException Invalid json output: not json at all
chain invoke: 50
chain batch: [20, 30, 40]
pydantic instructions first line: The output should be formatted as a JSON instance that conforms to the JSON schema below.
pydantic instructions mentions setup: True
```

## Diffs (consecutive eras)

--- stdout: 2023 (langchain-core 0.1 (first release year)) → 2024 (langchain-core 0.3) ---
--- 2023 (langchain-core 0.1 (first release year)) stdout
+++ 2024 (langchain-core 0.3) stdout
@@ -4,12 +4,13 @@
 chat messages: [('system', 'You are helpful.'), ('human', '2+2?')]
 message types: ['system', 'human', 'ai']
 message dict keys: ['data', 'type']
-message dict data keys: ['additional_kwargs', 'content', 'example', 'type']
+message dict data keys: ['additional_kwargs', 'content', 'example', 'id', 'name', 'response_metadata', 'type']
 str parser: 'answer'
 str parser plain: 'plain'
 json parser: {'a': 1, 'b': [2, 3]}
 json parser fenced: {'a': 1}
-json invalid: no error
+json invalid raises: OutputParserException Invalid json output: not json at all
 chain invoke: 50
 chain batch: [20, 30, 40]
-pydantic parser raises: ImportError cannot import name 'PydanticOutputParser' from 'langchain_core.output_parsers' (<path>
+pydantic instructions first line: The output should be formatted as a JSON instance that conforms to the JSON schema below.
+pydantic instructions mentions setup: True

--- stderr: 2023 (langchain-core 0.1 (first release year)) → 2024 (langchain-core 0.3): identical ---

--- stdout: 2024 (langchain-core 0.3) → 2026 (langchain-core 1.9) ---
--- 2024 (langchain-core 0.3) stdout
+++ 2026 (langchain-core 1.9) stdout
@@ -4,7 +4,7 @@
 chat messages: [('system', 'You are helpful.'), ('human', '2+2?')]
 message types: ['system', 'human', 'ai']
 message dict keys: ['data', 'type']
-message dict data keys: ['additional_kwargs', 'content', 'example', 'id', 'name', 'response_metadata', 'type']
+message dict data keys: ['additional_kwargs', 'content', 'id', 'name', 'response_metadata', 'type']
 str parser: 'answer'
 str parser plain: 'plain'
 json parser: {'a': 1, 'b': [2, 3]}

--- stderr: 2024 (langchain-core 0.3) → 2026 (langchain-core 1.9): identical ---

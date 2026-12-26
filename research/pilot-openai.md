# dep-time-machine report

Snippet: `research/probes/openai_probe.py`  ·  Eras: `research/probes/eras_openai.json`

# dep-time-machine results

## Summary

Era                | Exit | Stdout   | Stderr  | Warnings | Time  | Installed     
------------------ | ---- | -------- | ------- | -------- | ----- | --------------
2021 (openai 0.11) | 0    | 12 lines | 0 lines | 0        | 0.34s | openai==0.11.5
2024 (openai 1.58) | 0    | 17 lines | 0 lines | 0        | 1.4s  | openai==1.58.1
2026 (openai 3.76) | 0    | 17 lines | 0 lines | 0        | 1.28s | openai==3.76.1

## Warnings

No warnings captured in stderr.

## 2021 (openai 0.11)

Exit code: 0  |  0.34s  |  openai==0.11.5

### stdout
```
has OpenAI client: False
has ChatCompletion: False
has Completion: True
error names: ['APIError', 'InvalidRequestError', 'OpenAIError']
client construction raises: AttributeError module 'openai' has no attribute 'OpenAI'
module api_base: https://api.openai.com/v1
missing key raises: AttributeError module 'openai' has no attribute 'OpenAI'
completion model raises: ModuleNotFoundError No module named 'openai.types'
invalid completion raises: ModuleNotFoundError No module named 'openai.types'
pydantic tool raises: ModuleNotFoundError No module named 'pydantic'
NOT_GIVEN repr: 'missing'
old error module: ['APIConnectionError', 'APIError', 'AuthenticationError', 'InvalidRequestError', 'OpenAIError', 'PermissionError', 'RateLimitError', 'ServiceUnavailableError', 'SignatureVerificationError']
```

## 2024 (openai 1.58)

Exit code: 0  |  1.4s  |  openai==1.58.1

### stdout
```
has OpenAI client: True
has ChatCompletion: True
has Completion: True
error names: ['APIConnectionError', 'APIError', 'APIResponseValidationError', 'APIStatusError', 'APITimeoutError', 'AuthenticationError', 'BadRequestError', 'ConflictError', 'ContentFilterFinishReasonError', 'InternalServerError', 'LengthFinishReasonError', 'NotFoundError', 'OpenAIError', 'PermissionDeniedError', 'RateLimitError', 'UnprocessableEntityError', '_AmbiguousModuleClientUsageError']
client base_url: https://api.openai.com/v1/
client max_retries: 2
client timeout: Timeout(connect=5.0, read=600.0, write=600.0, pool=600.0)
missing key raises: OpenAIError The api_key client option must be set either by passing api_key to the client or by setting the OPENAI_API_KEY environment variable
completion dump keys: ['choices', 'created', 'id', 'model', 'object', 'service_tier', 'system_fingerprint', 'usage']
completion choice content: hi
completion extra field kept: True
invalid completion raises: ValidationError 4 validation errors for ChatCompletion
pydantic tool type: function
pydantic tool params: ['city', 'unit']
pydantic tool required: ['city', 'unit']
NOT_GIVEN repr: NOT_GIVEN
old error module raises: ImportError cannot import name 'error' from 'openai' (/home/hatch/.cache/dep-time-machine/venvs/e09f20c7866d0313/lib/python3.12/site
```

## 2026 (openai 3.76)

Exit code: 0  |  1.28s  |  openai==3.76.1

### stdout
```
has OpenAI client: True
has ChatCompletion: True
has Completion: True
error names: ['APIConnectionError', 'APIError', 'APIResponseValidationError', 'APIStatusError', 'APITimeoutError', 'AuthenticationError', 'BadRequestError', 'ConflictError', 'ContentFilterFinishReasonError', 'InternalServerError', 'InvalidWebhookSignatureError', 'LengthFinishReasonError', 'NotFoundError', 'OAuthError', 'OpenAIError', 'PermissionDeniedError', 'RateLimitError', 'UnprocessableEntityError', 'WebSocketConnectionClosedError', 'WebSocketQueueFullError', '_AmbiguousModuleClientUsageError']
client base_url: https://api.openai.com/v1/
client max_retries: 2
client timeout: Timeout(connect=5.0, read=600, write=600, pool=600)
missing key raises: OpenAIError Missing credentials. Please pass an `api_key`, `workload_identity`, `admin_api_key`, or set the `OPENAI_API_KEY` or `OPENAI_ADMIN_KEY` environment variable.
completion dump keys: ['choices', 'created', 'id', 'metadata', 'model', 'moderation', 'object', 'service_tier', 'system_fingerprint', 'usage']
completion choice content: hi
completion extra field kept: True
invalid completion raises: ValidationError 4 validation errors for ChatCompletion
pydantic tool type: function
pydantic tool params: ['city', 'unit']
pydantic tool required: ['city', 'unit']
NOT_GIVEN repr: NOT_GIVEN
old error module raises: ImportError cannot import name 'error' from 'openai' (/home/hatch/.cache/dep-time-machine/venvs/4faf4239f4204174/lib/python3.12/site
```

## Diffs (consecutive eras)

--- stdout: 2021 (openai 0.11) → 2024 (openai 1.58) ---
--- 2021 (openai 0.11) stdout
+++ 2024 (openai 1.58) stdout
@@ -1,12 +1,17 @@
-has OpenAI client: False
-has ChatCompletion: False
+has OpenAI client: True
+has ChatCompletion: True
 has Completion: True
-error names: ['APIError', 'InvalidRequestError', 'OpenAIError']
-client construction raises: AttributeError module 'openai' has no attribute 'OpenAI'
-module api_base: https://api.openai.com/v1
-missing key raises: AttributeError module 'openai' has no attribute 'OpenAI'
-completion model raises: ModuleNotFoundError No module named 'openai.types'
-invalid completion raises: ModuleNotFoundError No module named 'openai.types'
-pydantic tool raises: ModuleNotFoundError No module named 'pydantic'
-NOT_GIVEN repr: 'missing'
-old error module: ['APIConnectionError', 'APIError', 'AuthenticationError', 'InvalidRequestError', 'OpenAIError', 'PermissionError', 'RateLimitError', 'ServiceUnavailableError', 'SignatureVerificationError']
+error names: ['APIConnectionError', 'APIError', 'APIResponseValidationError', 'APIStatusError', 'APITimeoutError', 'AuthenticationError', 'BadRequestError', 'ConflictError', 'ContentFilterFinishReasonError', 'InternalServerError', 'LengthFinishReasonError', 'NotFoundError', 'OpenAIError', 'PermissionDeniedError', 'RateLimitError', 'UnprocessableEntityError', '_AmbiguousModuleClientUsageError']
+client base_url: https://api.openai.com/v1/
+client max_retries: 2
+client timeout: Timeout(connect=5.0, read=600.0, write=600.0, pool=600.0)
+missing key raises: OpenAIError The api_key client option must be set either by passing api_key to the client or by setting the OPENAI_API_KEY environment variable
+completion dump keys: ['choices', 'created', 'id', 'model', 'object', 'service_tier', 'system_fingerprint', 'usage']
+completion choice content: hi
+completion extra field kept: True
+invalid completion raises: ValidationError 4 validation errors for ChatCompletion
+pydantic tool type: function
+pydantic tool params: ['city', 'unit']
+pydantic tool required: ['city', 'unit']
+NOT_GIVEN repr: NOT_GIVEN
+old error module raises: ImportError cannot import name 'error' from 'openai' (<path>

--- stderr: 2021 (openai 0.11) → 2024 (openai 1.58): identical ---

--- stdout: 2024 (openai 1.58) → 2026 (openai 3.76) ---
--- 2024 (openai 1.58) stdout
+++ 2026 (openai 3.76) stdout
@@ -1,12 +1,12 @@
 has OpenAI client: True
 has ChatCompletion: True
 has Completion: True
-error names: ['APIConnectionError', 'APIError', 'APIResponseValidationError', 'APIStatusError', 'APITimeoutError', 'AuthenticationError', 'BadRequestError', 'ConflictError', 'ContentFilterFinishReasonError', 'InternalServerError', 'LengthFinishReasonError', 'NotFoundError', 'OpenAIError', 'PermissionDeniedError', 'RateLimitError', 'UnprocessableEntityError', '_AmbiguousModuleClientUsageError']
+error names: ['APIConnectionError', 'APIError', 'APIResponseValidationError', 'APIStatusError', 'APITimeoutError', 'AuthenticationError', 'BadRequestError', 'ConflictError', 'ContentFilterFinishReasonError', 'InternalServerError', 'InvalidWebhookSignatureError', 'LengthFinishReasonError', 'NotFoundError', 'OAuthError', 'OpenAIError', 'PermissionDeniedError', 'RateLimitError', 'UnprocessableEntityError', 'WebSocketConnectionClosedError', 'WebSocketQueueFullError', '_AmbiguousModuleClientUsageError']
 client base_url: https://api.openai.com/v1/
 client max_retries: 2
-client timeout: Timeout(connect=5.0, read=600.0, write=600.0, pool=600.0)
-missing key raises: OpenAIError The api_key client option must be set either by passing api_key to the client or by setting the OPENAI_API_KEY environment variable
-completion dump keys: ['choices', 'created', 'id', 'model', 'object', 'service_tier', 'system_fingerprint', 'usage']
+client timeout: Timeout(connect=5.0, read=600, write=600, pool=600)
+missing key raises: OpenAIError Missing credentials. Please pass an `api_key`, `workload_identity`, `admin_api_key`, or set the `OPENAI_API_KEY` or `OPENAI_ADMIN_KEY` environment variable.
+completion dump keys: ['choices', 'created', 'id', 'metadata', 'model', 'moderation', 'object', 'service_tier', 'system_fingerprint', 'usage']
 completion choice content: hi
 completion extra field kept: True
 invalid completion raises: ValidationError 4 validation errors for ChatCompletion

--- stderr: 2024 (openai 1.58) → 2026 (openai 3.76): identical ---

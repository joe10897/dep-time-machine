# dep-time-machine report

Snippet: `research/probes/boto3_probe.py`  ·  Eras: `research/probes/eras_boto3.json`

# dep-time-machine results

## Summary

Era               | Exit | Stdout   | Stderr  | Warnings | Time  | Installed     
----------------- | ---- | -------- | ------- | -------- | ----- | --------------
2021 (boto3 1.20) | 0    | 23 lines | 2 lines | 1        | 0.85s | boto3==1.20.26
2024 (boto3 1.35) | 0    | 23 lines | 0 lines | 0        | 1.13s | boto3==1.35.90
2026 (boto3 1.45) | 0    | 23 lines | 0 lines | 0        | 1.07s | boto3==1.45.8 

## Warnings

- 2021 (boto3 1.20): 1 warning(s) (DeprecationWarning x1)
  - DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13
- 2024 (boto3 1.35): no warnings
- 2026 (boto3 1.45): no warnings
- Gone in 2024 (boto3 1.35): DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13

## 2021 (boto3 1.20)

Exit code: 0  |  0.85s  |  boto3==1.20.26

### stdout
```
s3 endpoint: https://s3.amazonaws.com
s3 service name: s3
available has s3/dynamodb: True True
s3 regions has us-east-1/eu-west-1: True True
param type error: TypeError expected string or bytes-like object, got 'int'
param unknown error: Parameter validation failed: | Unknown parameter in input: "Nonsense", must be one of: ACL, Body, Bucket, CacheControl, ContentDisposition, ContentEncoding, Con
stubbed get: 5 text/plain b'hello'
client error: 404 Not Found status: 404
client error str: An error occurred (404) when calling the HeadBucket operation: Not Found
ddb serialize str {'S': 'hello'}
ddb serialize int {'N': '42'}
ddb serialize decimal {'N': '1.50'}
ddb serialize bool {'BOOL': True}
ddb serialize none {'NULL': True}
ddb serialize list {'L': [{'N': '1'}, {'S': 'a'}]}
ddb serialize map {'M': {'a': {'N': '1'}}}
ddb serialize strset {'SS': ['x', 'y']}
ddb serialize binary {'B': b'\x00\xff'}
ddb deserialize N: 42 Decimal
ddb float error: TypeError Float types are not supported. Use Decimal types instead.
config retries: None
config connect/read timeout: 60 60
resource bucket: my-bucket s3.Bucket
```

### stderr
```
/home/hatch/.cache/dep-time-machine/venvs/ff1bc86941df8966/lib/python3.12/site-packages/botocore/utils.py:25: DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13
  import cgi
```

## 2024 (boto3 1.35)

Exit code: 0  |  1.13s  |  boto3==1.35.90

### stdout
```
s3 endpoint: https://s3.amazonaws.com
s3 service name: s3
available has s3/dynamodb: True True
s3 regions has us-east-1/eu-west-1: True True
param type error: TypeError expected string or bytes-like object, got 'int'
param unknown error: Parameter validation failed: | Unknown parameter in input: "Nonsense", must be one of: ACL, Body, Bucket, CacheControl, ContentDisposition, ContentEncoding, Con
stubbed get: 5 text/plain b'hello'
client error: 404 Not Found status: 404
client error str: An error occurred (404) when calling the HeadBucket operation: Not Found
ddb serialize str {'S': 'hello'}
ddb serialize int {'N': '42'}
ddb serialize decimal {'N': '1.50'}
ddb serialize bool {'BOOL': True}
ddb serialize none {'NULL': True}
ddb serialize list {'L': [{'N': '1'}, {'S': 'a'}]}
ddb serialize map {'M': {'a': {'N': '1'}}}
ddb serialize strset {'SS': ['x', 'y']}
ddb serialize binary {'B': b'\x00\xff'}
ddb deserialize N: 42 Decimal
ddb float error: TypeError Float types are not supported. Use Decimal types instead.
config retries: None
config connect/read timeout: 60 60
resource bucket: my-bucket s3.Bucket
```

## 2026 (boto3 1.45)

Exit code: 0  |  1.07s  |  boto3==1.45.8

### stdout
```
s3 endpoint: https://s3.amazonaws.com
s3 service name: s3
available has s3/dynamodb: True True
s3 regions has us-east-1/eu-west-1: True True
param type error: TypeError expected string or bytes-like object, got 'int'
param unknown error: Parameter validation failed: | Unknown parameter in input: "Nonsense", must be one of: ACL, Body, Bucket, CacheControl, ContentDisposition, ContentEncoding, Con
stubbed get: 5 text/plain b'hello'
client error: 404 Not Found status: 404
client error str: An error occurred (404) when calling the HeadBucket operation: Not Found
ddb serialize str {'S': 'hello'}
ddb serialize int {'N': '42'}
ddb serialize decimal {'N': '1.50'}
ddb serialize bool {'BOOL': True}
ddb serialize none {'NULL': True}
ddb serialize list {'L': [{'N': '1'}, {'S': 'a'}]}
ddb serialize map {'M': {'a': {'N': '1'}}}
ddb serialize strset {'SS': ['x', 'y']}
ddb serialize binary {'B': b'\x00\xff'}
ddb deserialize N: 42 Decimal
ddb float error: TypeError Float types are not supported. Use Decimal types instead.
config retries: None
config connect/read timeout: 60 60
resource bucket: my-bucket s3.Bucket
```

## Diffs (consecutive eras)

--- stdout: 2021 (boto3 1.20) → 2024 (boto3 1.35): identical ---

--- stderr: 2021 (boto3 1.20) → 2024 (boto3 1.35) ---
--- 2021 (boto3 1.20) stderr
+++ 2024 (boto3 1.35) stderr
@@ -1,2 +0,0 @@
-<path>:25: DeprecationWarning: 'cgi' is deprecated and slated for removal in Python 3.13
-  import cgi

--- stdout: 2024 (boto3 1.35) → 2026 (boto3 1.45): identical ---

--- stderr: 2024 (boto3 1.35) → 2026 (boto3 1.45): identical ---

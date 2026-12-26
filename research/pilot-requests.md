# dep-time-machine report

Snippet: `research/probes/requests_probe.py`  ·  Eras: `research/probes/eras_requests.json`

# dep-time-machine results

## Summary

Era                  | Exit | Stdout  | Stderr  | Warnings | Time  | Installed       
-------------------- | ---- | ------- | ------- | -------- | ----- | ----------------
2021 (requests 2.26) | 0    | 6 lines | 0 lines | 0        | 0.18s | requests==2.26.0
2024 (requests 2.32) | 0    | 6 lines | 0 lines | 0        | 0.22s | requests==2.32.3
2026 (requests 2.34) | 0    | 6 lines | 0 lines | 0        | 0.18s | requests==2.34.2

## Warnings

No warnings captured in stderr.

## 2021 (requests 2.26)

Exit code: 0  |  0.18s  |  requests==2.26.0

### stdout
```
default UA: python-requests/2.26.0
prepared url: https://example.com/search?q=a+b%26c&page=2
auth header: Basic dXNlcjpwYXNz
cookies: {'session': 'abc'}
invalid scheme raises: InvalidSchema No connection adapters were found for 'ftp://example.com/file'
guessed filename: None
```

## 2024 (requests 2.32)

Exit code: 0  |  0.22s  |  requests==2.32.3

### stdout
```
default UA: python-requests/2.32.3
prepared url: https://example.com/search?q=a+b%26c&page=2
auth header: Basic dXNlcjpwYXNz
cookies: {'session': 'abc'}
invalid scheme raises: InvalidSchema No connection adapters were found for 'ftp://example.com/file'
guessed filename: None
```

## 2026 (requests 2.34)

Exit code: 0  |  0.18s  |  requests==2.34.2

### stdout
```
default UA: python-requests/2.34.2
prepared url: https://example.com/search?q=a+b%26c&page=2
auth header: Basic dXNlcjpwYXNz
cookies: {'session': 'abc'}
invalid scheme raises: InvalidSchema No connection adapters were found for 'ftp://example.com/file'
guessed filename: None
```

## Diffs (consecutive eras)

--- stdout: 2021 (requests 2.26) → 2024 (requests 2.32): identical ---

--- stderr: 2021 (requests 2.26) → 2024 (requests 2.32): identical ---

--- stdout: 2024 (requests 2.32) → 2026 (requests 2.34): identical ---

--- stderr: 2024 (requests 2.32) → 2026 (requests 2.34): identical ---

# dep-time-machine report

Snippet: `research/probes/aiohttp_probe.py`  ·  Eras: `research/probes/eras_aiohttp.json`

# dep-time-machine results

## Summary

Era                                                                            | Exit | Stdout  | Stderr  | Warnings | Time  | Installed       
------------------------------------------------------------------------------ | ---- | ------- | ------- | -------- | ----- | ----------------
2021 (aiohttp 3.9.0 (earliest stable cp312; 2021 3.8.1 uninstallable on 3.12)) | 0    | 9 lines | 0 lines | 0        | 0.29s | aiohttp==3.9.0  
2024 (aiohttp 3.11.11)                                                         | 0    | 9 lines | 0 lines | 0        | 0.33s | aiohttp==3.11.11
2026 (aiohttp 3.14.5)                                                          | 0    | 9 lines | 0 lines | 0        | 0.33s | aiohttp==3.14.5 

## Warnings

No warnings captured in stderr.

## 2021 (aiohttp 3.9.0 (earliest stable cp312; 2021 3.8.1 uninstallable on 3.12))

Exit code: 0  |  0.29s  |  aiohttp==3.9.0

### stdout
```
response: (200, 'text/plain', 'utf-8', 'hello', None)
json response: (200, 'application/json', '{"b": 1, "a": [1, 2]}')
redirect: (302, '/new%20place', 'Found')
not found: (404, 'Not Found', 'missing thing')
timeout defaults: (None, None, None, None, 5)
form content-type: 'application/x-www-form-urlencoded'
url_for: '/users/42'
unknown route: KeyError 'nope'
bad status: <Response  not prepared>
```

## 2024 (aiohttp 3.11.11)

Exit code: 0  |  0.33s  |  aiohttp==3.11.11

### stdout
```
response: (200, 'text/plain', 'utf-8', 'hello', None)
json response: (200, 'application/json', '{"b": 1, "a": [1, 2]}')
redirect: (302, '/new%20place', 'Found')
not found: (404, 'Not Found', 'missing thing')
timeout defaults: (None, None, None, None, 5)
form content-type: 'application/x-www-form-urlencoded'
url_for: '/users/42'
unknown route: KeyError 'nope'
bad status: <Response  not prepared>
```

## 2026 (aiohttp 3.14.5)

Exit code: 0  |  0.33s  |  aiohttp==3.14.5

### stdout
```
response: (200, 'text/plain', 'utf-8', 'hello', None)
json response: (200, 'application/json', '{"b": 1, "a": [1, 2]}')
redirect: (302, '/new%20place', 'Found')
not found: (404, 'Not Found', 'missing thing')
timeout defaults: (None, None, None, None, 5)
form content-type: 'application/x-www-form-urlencoded'
url_for: '/users/42'
unknown route: KeyError 'nope'
bad status: <Response  not prepared>
```

## Diffs (consecutive eras)

--- stdout: 2021 (aiohttp 3.9.0 (earliest stable cp312; 2021 3.8.1 uninstallable on 3.12)) → 2024 (aiohttp 3.11.11): identical ---

--- stderr: 2021 (aiohttp 3.9.0 (earliest stable cp312; 2021 3.8.1 uninstallable on 3.12)) → 2024 (aiohttp 3.11.11): identical ---

--- stdout: 2024 (aiohttp 3.11.11) → 2026 (aiohttp 3.14.5): identical ---

--- stderr: 2024 (aiohttp 3.11.11) → 2026 (aiohttp 3.14.5): identical ---

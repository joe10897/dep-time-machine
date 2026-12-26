"""Probe: urllib3 behaviour across eras (offline, deterministic)."""
import urllib3
from urllib3.util import parse_url, Retry, Timeout, make_headers
from urllib3.exceptions import MaxRetryError, LocationParseError

# 1. URL parsing
u = parse_url("https://user:pass@example.com:8443/path?q=1#frag")
print("parsed:", u.scheme, u.host, u.port, u.path, u.query, u.fragment, u.auth)

# 2. URL normalization-ish: default port / case
u2 = parse_url("HTTP://EXAMPLE.COM/Path")
print("parsed2:", u2.scheme, u2.host, u2.port, u2.path)

# 3. Retry defaults + backoff sequence
r = Retry(total=3, backoff_factor=0.5)
print("retry total:", r.total, "backoff:", [r.get_backoff_time() for _ in range(2)])
r2 = Retry(total=5, status_forcelist=[500, 502])
print("retry forcelist:", sorted(r2.status_forcelist), "respect retry-after:", r2.respect_retry_after_header)

# 4. Timeout defaults
t = Timeout(connect=2.0, read=5.0)
print("timeout:", t.connect_timeout, t.read_timeout, t.total)

# 5. make_headers basic auth
h = make_headers(basic_auth="user:pass", keep_alive=True)
print("headers:", sorted(h.items()))

# 6. invalid URL error path
try:
    parse_url("http://[invalid")
    print("bad url: no error")
except Exception as exc:
    print("bad url raises:", type(exc).__name__, str(exc)[:80])

# 7. PoolManager defaults (no request made)
pm = urllib3.PoolManager(num_pools=2, maxsize=4)
print("pool num_pools:", pm.connection_pool_kw.get("maxsize"), len(pm.pools._container) if hasattr(pm.pools, "_container") else "n/a")

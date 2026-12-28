"""Probe: uvicorn behaviour across eras (offline, deterministic)."""
import logging

from uvicorn import Config
from uvicorn.logging import DefaultFormatter
from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware


def show(label, fn):
    try:
        print(label, repr(fn()))
    except Exception as exc:
        print(label, type(exc).__name__, str(exc))


async def app(scope, receive, send):
    pass


# 1. config defaults
c = Config(app=app)
show("defaults:", lambda: (c.host, c.port, c.log_level, c.loop, c.http, c.ws, c.workers, c.reload))
show("defaults2:", lambda: (c.proxy_headers, c.server_header, c.date_header, c.timeout_keep_alive, c.limit_concurrency))
# 2. forwarded allow ips default
show("forwarded_allow_ips:", lambda: c.forwarded_allow_ips)
# 3. bad app string load error path
show("bad app:", lambda: Config(app="no_such_module_xyz:app").load())
# 4. bad port type error path
show("bad port:", lambda: Config(app=app, port="notaport").port)
# 5. log formatter rendering
fmt = DefaultFormatter("%(levelprefix)s %(message)s")
record = logging.LogRecord("uvicorn", logging.INFO, "x.py", 1, "hello %s", ("world",), None)
show("log format:", lambda: fmt.format(record))
# 6. proxy headers middleware scope transform
seen = {}
async def inner(scope, receive, send):
    seen.update(scope)
mw = ProxyHeadersMiddleware(inner, trusted_hosts="*")
scope = {"type": "http", "client": ("127.0.0.1", 1234), "scheme": "http",
         "headers": [(b"x-forwarded-for", b"1.2.3.4, 5.6.7.8"), (b"x-forwarded-proto", b"https")]}
import asyncio
asyncio.get_event_loop_policy().new_event_loop().run_until_complete(mw(scope, None, None))
show("proxy scope:", lambda: (seen.get("client"), seen.get("scheme")))
# 7. ssl / h11 defaults via config attributes
show("backlog:", lambda: (c.backlog, c.timeout_graceful_shutdown, c.limit_max_requests))

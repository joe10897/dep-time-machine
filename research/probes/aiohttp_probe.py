"""Probe: aiohttp behaviour across eras (offline, deterministic)."""
import asyncio
from aiohttp import ClientTimeout, FormData, web


def show(label, fn):
    try:
        print(label, repr(fn()))
    except Exception as exc:  # error paths are behaviour too
        print(label, type(exc).__name__, str(exc))


# 1. plain response defaults
r = web.Response(text="hello")
show("response:", lambda: (r.status, r.content_type, r.charset, r.text, r.headers.get("Content-Length")))
# 2. json response rendering
r = web.json_response({"b": 1, "a": [1, 2]})
show("json response:", lambda: (r.status, r.content_type, r.text))
# 3. redirect response
r = web.HTTPFound("/new place")
show("redirect:", lambda: (r.status, r.headers.get("Location"), r.reason))
# 4. not-found exception text
r = web.HTTPNotFound(text="missing thing")
show("not found:", lambda: (r.status, r.reason, r.text))
# 5. client timeout defaults
t = ClientTimeout()
show("timeout defaults:", lambda: (t.total, t.connect, t.sock_read, t.sock_connect, t.ceil_threshold))
# 6. form data payload fields
fd = FormData()
fd.add_field("name", "Ada")
fd.add_field("count", "3")
payload = fd()
show("form content-type:", lambda: payload.headers.get("Content-Type", "").split(";")[0])
# 7. routing url generation + unknown route error
async def handler(request):
    return web.Response(text="ok")

app = web.Application()
app.router.add_get("/users/{id}", handler, name="user")
show("url_for:", lambda: str(app.router["user"].url_for(id="42")))
show("unknown route:", lambda: app.router["nope"])
# 8. invalid status code error path
show("bad status:", lambda: web.Response(status=999))

"""Probe: starlette behaviour across eras (offline, deterministic)."""
from starlette import status
from starlette.datastructures import Headers, QueryParams, URL
from starlette.exceptions import HTTPException
from starlette.responses import JSONResponse, PlainTextResponse, RedirectResponse
from starlette.routing import Route, Router


def show(label, fn):
    try:
        print(label, repr(fn()))
    except Exception as exc:
        print(label, type(exc).__name__, str(exc))


# 1. JSON response body/headers
r = JSONResponse({"b": 1, "a": [1, 2]})
show("json:", lambda: (r.status_code, r.body, r.headers.get("content-type"), r.headers.get("content-length")))
# 2. plain text response defaults
r = PlainTextResponse("hello")
show("text:", lambda: (r.status_code, r.body, r.headers.get("content-type")))
# 3. redirect response
r = RedirectResponse("/new place")
show("redirect:", lambda: (r.status_code, r.headers.get("location")))
# 4. HTTPException default detail
show("http exc:", lambda: (HTTPException(404).status_code, HTTPException(404).detail))
show("http exc 422:", lambda: HTTPException(422).detail)
# 5. status constant names (renames are drift)
show("422 const old:", lambda: hasattr(status, "HTTP_422_UNPROCESSABLE_ENTITY"))
show("422 const new:", lambda: hasattr(status, "HTTP_422_UNPROCESSABLE_CONTENT"))
# 6. URL parsing + invalid port error path
u = URL("https://example.com:8443/a/b?q=hello world&x=1")
show("url:", lambda: (u.scheme, u.hostname, u.port, u.path.split("/"), u.query))
show("bad port:", lambda: URL("https://example.com:notaport/").port)
# 7. query params multi-value handling
q = QueryParams("a=1&a=2&b=hello+world&c")
show("query:", lambda: (q.get("a"), q.getlist("a"), q.get("b"), q.get("c"), q.get("missing", "dflt")))
# 8. headers case-insensitivity + routing url generation
h = Headers({"Content-Type": "text/plain", "X-Test": "1"})
show("headers:", lambda: (h.get("content-type"), h.get("x-test"), sorted(h.keys())))
async def home(request):
    pass
router = Router(routes=[Route("/users/{id:int}", home, name="user")])
show("url_path_for:", lambda: str(router.url_path_for("user", id=42)).split("/"))
show("bad url_path_for:", lambda: router.url_path_for("nope"))

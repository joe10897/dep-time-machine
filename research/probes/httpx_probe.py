"""Probe: httpx behaviour across eras (offline via MockTransport)."""
import httpx

def handler(request):
    if request.url.path == "/json":
        return httpx.Response(200, json={"ok": True, "items": [3, 1, 2]})
    if request.url.path == "/echo":
        return httpx.Response(201, text=request.content.decode(), headers={"x-echo": "yes"})
    return httpx.Response(404, text="nope")

transport = httpx.MockTransport(handler)
client = httpx.Client(transport=transport, base_url="https://example.com")

# 1. basic GET + json
r = client.get("/json")
print("json:", r.status_code, r.json())
print("json content-type:", r.headers.get("content-type"))
# 2. POST echo
r = client.post("/echo", content="hello httpx")
print("echo:", r.status_code, repr(r.text), r.headers.get("x-echo"))
# 3. URL parsing / joining / params encoding
url = httpx.URL("https://example.com/search", params={"q": "a b&c", "page": 2})
print("url:", str(url))
print("url host/path:", url.host, url.path)
# 4. headers case-insensitivity + defaults
headers = httpx.Headers({"Content-Type": "text/plain", "X-Custom": "1"})
print("header lookup:", headers.get("content-type"), headers.get("x-custom"))
print("default UA present:", "user-agent" in client.headers)
# 5. 404 + raise_for_status error path
r = client.get("/missing")
print("404:", r.status_code, repr(r.text))
try:
    r.raise_for_status()
except httpx.HTTPStatusError as exc:
    print("raise_for_status:", type(exc).__name__, str(exc)[:90])
# 6. timeout / limits defaults
print("timeout default:", client.timeout)
# 7. invalid URL error path
try:
    httpx.URL("http://[invalid")
    print("invalid url: no error")
except Exception as exc:
    print("invalid url raises:", type(exc).__name__, str(exc)[:80])

"""Probe: requests behaviour across eras (offline, deterministic)."""
import requests
from requests import Session, PreparedRequest
from requests.auth import HTTPBasicAuth
from requests.cookies import RequestsCookieJar
from requests.utils import default_headers, guess_filename

# 1. default headers
print("default UA:", default_headers()["User-Agent"])
# 2. URL preparation / encoding
req = PreparedRequest()
req.prepare(method="GET", url="https://example.com/search", params={"q": "a b&c", "page": 2})
print("prepared url:", req.url)
# 3. basic auth header
req2 = PreparedRequest()
req2.prepare(method="GET", url="https://example.com/", auth=HTTPBasicAuth("user", "pass"))
print("auth header:", req2.headers.get("Authorization"))
# 4. cookie jar behaviour
jar = RequestsCookieJar()
jar.set("session", "abc", domain="example.com", path="/")
print("cookies:", jar.get_dict())
# 5. error path: invalid URL scheme
try:
    Session().get("ftp://example.com/file", timeout=1)
except Exception as exc:
    print("invalid scheme raises:", type(exc).__name__, str(exc)[:80])
# 6. guess_filename from content-disposition-ish object
class Resp:
    headers = {"Content-Disposition": 'attachment; filename="report 2024.pdf"'}
    url = "https://example.com/download"
print("guessed filename:", guess_filename(Resp()))

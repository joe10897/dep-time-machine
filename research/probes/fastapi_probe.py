"""Probe: fastapi behaviour across eras (offline, deterministic).

Era-appropriate transitive pins (pydantic, and requests/httpx for the
starlette TestClient of that era) live in eras_fastapi.json; without
them the resolver pairs old fastapi with incompatible pydantic, which
is a transitive artifact, not drift.
"""
import json

from fastapi import FastAPI, Header, HTTPException, Query
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI(title="probe")


class Item(BaseModel):
    name: str
    price: float
    tags: list = []


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = Query(default="all", max_length=10)):
    return {"item_id": item_id, "q": q}


@app.post("/items", status_code=201)
def create_item(item: Item):
    return {"name": item.name, "price": item.price, "tags": item.tags}


@app.get("/whoami")
def whoami(x_token: str = Header(default="anon")):
    return {"token": x_token}


@app.get("/boom")
def boom():
    raise HTTPException(status_code=418, detail="teapot")


client = TestClient(app, raise_server_exceptions=False)


def show(label, resp):
    try:
        body = json.dumps(resp.json(), sort_keys=True)
    except Exception:
        body = repr(resp.text[:120])
    print(label, resp.status_code, body)


# 1. happy path + query default
show("get item:", client.get("/items/42"))
show("get item q:", client.get("/items/42", params={"q": "books"}))
# 2. path param type error (422 shape is behaviour)
show("bad path type:", client.get("/items/notanint"))
# 3. query constraint violation
show("long query:", client.get("/items/1", params={"q": "x" * 20}))
# 4. body validation: ok, missing field, wrong type
show("post ok:", client.post("/items", json={"name": "pen", "price": 1.5}))
show("post missing:", client.post("/items", json={"price": 1.5}))
show("post bad type:", client.post("/items", json={"name": "pen", "price": "free"}))
# 5. header default + provided
show("header default:", client.get("/whoami"))
show("header given:", client.get("/whoami", headers={"x-token": "secret"}))
# 6. HTTPException + unknown route
show("boom:", client.get("/boom"))
show("not found:", client.get("/nope"))
# 7. OpenAPI schema surface (paths, params, response codes)
schema = app.openapi()
# strip leading slash so --normalize does not mistake paths for fs paths
print("openapi paths:", sorted(p.lstrip("/") for p in schema["paths"]))
print("openapi version field:", schema["openapi"].split(".")[0])
item_post = schema["paths"]["/items"]["post"]
print("post responses:", sorted(item_post["responses"]))
components = sorted(schema.get("components", {}).get("schemas", {}))
print("component schemas:", components)

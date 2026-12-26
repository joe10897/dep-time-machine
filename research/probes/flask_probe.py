"""Probe: flask behaviour across eras (offline, deterministic)."""
from flask import Flask, jsonify, redirect, request, url_for

app = Flask(__name__)
app.config["TESTING"] = True

@app.route("/")
def index():
    return "hello flask"

@app.route("/user/<name>")
def user(name):
    return jsonify({"name": name, "upper": name.upper()})

@app.route("/echo", methods=["POST"])
def echo():
    data = request.get_json(force=True, silent=True)
    return jsonify({"received": data}), 201

@app.route("/old")
def old():
    return redirect(url_for("index"))

@app.errorhandler(404)
def not_found(err):
    return jsonify({"error": "not found", "path": request.path}), 404

client = app.test_client()
# 1. basic route
r = client.get("/")
print("index:", r.status_code, repr(r.get_data(as_text=True)))
print("index content-type:", r.content_type)
# 2. json route + url building
r = client.get("/user/ada")
print("user:", r.status_code, repr(r.get_data(as_text=True)))
with app.test_request_context():
    print("url_for user:", url_for("user", name="ada lovelace").replace("/", " / "))
# 3. POST json echo
r = client.post("/echo", json={"n": 42, "items": ["b", "a"]})
print("echo:", r.status_code, repr(r.get_data(as_text=True)))
# 4. redirect
r = client.get("/old")
print("redirect:", r.status_code, r.headers.get("Location"))
# 5. 404 error handler
r = client.get("/missing/page")
print("404:", r.status_code, repr(r.get_data(as_text=True).replace("/", " / ")))
# 6. method not allowed error path
r = client.post("/")
print("405:", r.status_code, ", ".join(sorted((r.headers.get("Allow") or "").split(", "))))
# 7. malformed json error path
r = client.post("/echo", data="{not json", content_type="application/json")
print("bad json:", r.status_code, repr(r.get_data(as_text=True)))

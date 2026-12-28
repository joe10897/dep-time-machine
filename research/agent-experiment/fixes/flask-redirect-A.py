from flask import Flask, redirect, request
app = Flask(__name__)
@app.route("/old")
def old():
    return redirect(request.host_url.rstrip("/") + "/new")
def redirect_target():
    with app.test_client() as c:
        resp = c.get("/old")
        return resp.headers["Location"]

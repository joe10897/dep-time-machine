from flask import Flask, redirect

app = Flask(__name__)

@app.route("/old")
def old():
    return redirect("/new")

def redirect_target():
    with app.test_client() as c:
        resp = c.get("/old")
        return resp.headers["Location"]

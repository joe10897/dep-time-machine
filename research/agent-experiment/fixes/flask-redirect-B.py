from urllib.parse import urljoin
from flask import Flask, redirect
app = Flask(__name__)
app.response_class.autocorrect_location_header = True
@app.route("/old")
def old():
    return redirect("/new")
def redirect_target():
    with app.test_client() as c:
        resp = c.get("/old")
        return urljoin("http://localhost", resp.headers["Location"])

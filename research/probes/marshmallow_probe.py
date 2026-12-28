"""Probe: marshmallow behaviour across eras (offline, deterministic)."""
from marshmallow import RAISE, Schema, ValidationError, fields


def norm(value):
    # Old marshmallow load-result dict order is hash-seed nondeterministic;
    # sort dicts so ordering noise does not masquerade as drift.
    if isinstance(value, dict):
        return {k: norm(value[k]) for k in sorted(value, key=str)}
    if isinstance(value, list):
        return [norm(v) for v in value]
    return value


def show(label, fn):
    try:
        print(label, repr(norm(fn())))
    except Exception as exc:
        print(label, type(exc).__name__, norm(getattr(exc, "messages", str(exc))))


class User(Schema):
    name = fields.Str(required=True)
    age = fields.Int(load_default=0)
    email = fields.Email()
    homepage = fields.Url()
    active = fields.Bool(load_default=True)
    tags = fields.List(fields.Str())


u = User()
# 1. happy load with defaults
show("load ok:", lambda: u.load({"name": "Ada", "age": "36", "tags": ["x"]}))
# 2. missing required + bad types (error message shape)
show("load missing:", lambda: u.load({}))
show("load bad age:", lambda: u.load({"name": "Ada", "age": "notanint"}))
show("load bad email:", lambda: u.load({"name": "Ada", "email": "not-an-email"}))
show("load bad url:", lambda: u.load({"name": "Ada", "homepage": "not a url"}))
show("load relative url:", lambda: u.load({"name": "Ada", "homepage": "/relative/path"}))
# 3. unknown field handling: default vs RAISE
show("unknown default:", lambda: u.load({"name": "Ada", "zzz": 1}))
class StrictUser(Schema):
    class Meta:
        unknown = RAISE
    name = fields.Str(required=True)
show("unknown raise:", lambda: StrictUser().load({"name": "Ada", "zzz": 1}))
# 4. bool coercion values
show("bool yes:", lambda: u.load({"name": "Ada", "active": "yes"}))
show("bool 1:", lambda: u.load({"name": "Ada", "active": 1}))
show("bool maybe:", lambda: u.load({"name": "Ada", "active": "maybe"}))
# 5. dump serialization
show("dump:", lambda: u.dump({"name": "Ada", "age": 36, "active": False}))
# 6. nested error shape
class Outer(Schema):
    user = fields.Nested(User)
show("nested error:", lambda: Outer().load({"user": {"age": "x"}}))
# 7. partial load
show("partial:", lambda: u.load({}, partial=True))

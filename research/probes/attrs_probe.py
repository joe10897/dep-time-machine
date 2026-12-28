"""Probe: attrs behaviour across eras (offline, deterministic)."""
import attrs
from attrs import define, field, frozen, validators


def show(label, fn):
    try:
        print(label, repr(fn()))
    except Exception as exc:
        print(label, type(exc).__name__, str(exc))


@define
class Point:
    x: int = field(validator=validators.instance_of(int))
    y: int = 0
    _secret: str = field(default="s", repr=False)


# 1. repr / eq / init alias for private attribute
p = Point(1, 2, secret="shh")
show("repr:", lambda: repr(p))
show("eq:", lambda: Point(1, 2) == Point(1, 2))
show("asdict:", lambda: attrs.asdict(p))
show("evolve:", lambda: attrs.evolve(p, y=9))
# 2. validator error path
show("validator error:", lambda: Point("notanint"))
# 3. missing / unknown init args
show("missing arg:", lambda: Point())
show("unknown arg:", lambda: Point(1, zzz=3))
# 4. frozen mutation error
@frozen
class Frozen:
    a: int

show("frozen hash:", lambda: hash(Frozen(1)) == hash(Frozen(1)))
def mutate():
    f = Frozen(1)
    f.a = 2
    return f
show("frozen mutate:", mutate)
# 5. ordering
@define(order=True)
class Item:
    rank: int

show("order:", lambda: sorted([Item(2), Item(1)]))
# 6. converter + factory defaults
@define
class Bag:
    items: list = field(factory=list)
    count: int = field(default="5", converter=int)

show("converter:", lambda: Bag())
show("factory isolation:", lambda: (lambda a, b: a.items is b.items)(Bag(), Bag()))
# 7. fields introspection names
show("field names:", lambda: [f.name for f in attrs.fields(Point)])
show("has attrs module define:", lambda: hasattr(attrs, "define"))

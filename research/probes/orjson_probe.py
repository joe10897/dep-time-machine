"""Probe: orjson behaviour across eras (offline, deterministic)."""
import datetime
import decimal
import uuid
from dataclasses import dataclass

import orjson


def show(label, fn):
    try:
        print(label, repr(fn()))
    except Exception as exc:
        print(label, type(exc).__name__, str(exc))


# 1. basic dumps + key sorting option
show("dumps:", lambda: orjson.dumps({"b": 1, "a": [1, 2.5, "x", True, None]}))
show("dumps sorted:", lambda: orjson.dumps({"b": 1, "a": 2}, option=orjson.OPT_SORT_KEYS))
# 2. datetime / date / uuid / dataclass serialization
show("datetime:", lambda: orjson.dumps(datetime.datetime(2021, 1, 2, 3, 4, 5, tzinfo=datetime.timezone.utc)))
show("datetime naive:", lambda: orjson.dumps(datetime.datetime(2021, 1, 2, 3, 4, 5)))
show("date:", lambda: orjson.dumps(datetime.date(2021, 1, 2)))
show("uuid:", lambda: orjson.dumps(uuid.UUID(int=42)))
@dataclass
class Rec:
    a: int
    b: str = "x"
show("dataclass:", lambda: orjson.dumps(Rec(1)))
# 3. int keys / tuple / bytes
show("int keys:", lambda: orjson.dumps({1: "a", 2: "b"}))
show("int keys opt:", lambda: orjson.dumps({1: "a"}, option=orjson.OPT_NON_STR_KEYS))
show("tuple:", lambda: orjson.dumps((1, 2)))
# 4. error paths: NaN, huge int, Decimal, surrogate
show("nan:", lambda: orjson.dumps(float("nan")))
show("huge int:", lambda: orjson.dumps(2 ** 64))
show("decimal:", lambda: orjson.dumps(decimal.Decimal("1.5")))
show("surrogate:", lambda: orjson.dumps("\ud800"))
# 5. loads + loads error shape
show("loads:", lambda: orjson.loads(b'{"a": [1, 2.5]}'))
show("loads bad:", lambda: orjson.loads(b"{not json"))
show("loads trailing:", lambda: orjson.loads(b"{} extra"))
# 6. indent option
show("indent:", lambda: orjson.dumps({"a": 1}, option=orjson.OPT_INDENT_2))

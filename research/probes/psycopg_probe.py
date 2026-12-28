"""Probe: psycopg behaviour across eras (offline, no database)."""
import datetime
import decimal
import uuid

import psycopg
from psycopg import conninfo, errors, sql
from psycopg.adapt import PyFormat, Transformer


def show(label, fn):
    try:
        print(label, repr(fn()))
    except Exception as exc:
        print(label, type(exc).__name__, str(exc))


t = Transformer()
# 1. adaptation (dump) of common types
for label, value in [
    ("int", 42), ("str", "o'clock"), ("bool", True), ("none", None),
    ("list", [1, 2, 3]), ("str list", ["a", "b"]), ("dict", {"a": 1}),
    ("decimal", decimal.Decimal("1.50")), ("bytes", b"\x00\xff"),
    ("date", datetime.date(2021, 1, 2)),
    ("datetime", datetime.datetime(2021, 1, 2, 3, 4, 5, tzinfo=datetime.timezone.utc)),
    ("uuid", uuid.UUID(int=42)),
]:
    show(f"dump {label}:", lambda v=value: t.get_dumper(v, PyFormat.TEXT).dump(v))
# 2. SQL composition quoting
show("identifier:", lambda: sql.Identifier('weird"name').as_string(None))
show("literal:", lambda: sql.Literal("o'clock").as_string(None))
show("placeholder:", lambda: sql.Placeholder("name").as_string(None))
# 3. conninfo parsing / building + error path
show("conninfo parse:", lambda: dict(sorted(conninfo.conninfo_to_dict("host=example.com port=5433 dbname=app user=ada").items())))
show("conninfo make:", lambda: conninfo.make_conninfo(host="example.com", dbname="app", password="p w"))
show("conninfo bad:", lambda: conninfo.conninfo_to_dict("host"))
# 4. error class sqlstate attributes
show("unique violation sqlstate:", lambda: errors.UniqueViolation.sqlstate)
show("undefined table sqlstate:", lambda: errors.UndefinedTable.sqlstate)
# 5. unsupported dump error path
show("dump object:", lambda: t.get_dumper(object(), PyFormat.TEXT).dump(object()))

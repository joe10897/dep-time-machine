"""Probe: redis-py behaviour across eras (offline, no server).

ConnectionPool URL parsing, RESP command packing, pipeline stacking,
exception shapes and encoder behaviour — nothing connects.
"""
import redis
from redis import exceptions as exc
from redis.connection import ConnectionPool

# 1. URL parsing: plain, auth+db, TLS
for label, url in [
    ("plain", "redis://localhost:6379/0"),
    ("auth", "redis://user:secret@cache.example.com:6380/3"),
    ("tls", "rediss://cache.example.com:6379/0"),
    ("unix", "unix:///tmp/redis.sock?db=2"),
]:
    pool = ConnectionPool.from_url(url)
    kwargs = {
        k: v
        for k, v in sorted(pool.connection_kwargs.items())
        if k in ("host", "port", "db", "username", "password", "path", "ssl")
        and v is not None
    }
    print("from_url", label, kwargs)
    print("from_url", label, "conn class:", pool.connection_class.__name__)

# 2. invalid scheme error path
try:
    ConnectionPool.from_url("http://localhost:6379/0")
except Exception as e:
    print("bad scheme:", type(e).__name__, str(e))

# 3. RESP command packing (wire format is behaviour)
pool = ConnectionPool(host="localhost", port=6379, db=0)
# Instantiate directly: get_connection() requires command_name in old
# majors and eagerly connects in new ones; pack_command is offline.
conn = pool.connection_class(**pool.connection_kwargs)
for label, args in [
    ("set ascii", ("SET", "key", "value")),
    ("set unicode", ("SET", "key", "中文")),
    ("set int", ("SET", "n", 42)),
    ("set bytes", ("SET", "b", b"\x00\xff")),
    ("get", ("GET", "key")),
]:
    print("pack", label, conn.pack_command(*args))

# 4. pipeline command stack (offline stacking)
r = redis.Redis(connection_pool=pool)
pipe = r.pipeline()
pipe.set("a", "1").get("a").incrby("n", 5)
print("pipeline stack:", [(entry[0], entry[1]) for entry in pipe.command_stack])

# 5. exception shapes and hierarchy
for cls, msg in [
    (exc.ResponseError, "ERR unknown command"),
    (exc.AuthenticationError, "invalid password"),
    (exc.ConnectionError, "Error 111 connecting to localhost:6379"),
    (exc.TimeoutError, "Timeout reading from socket"),
    (exc.DataError, "Invalid input of type: 'dict'"),
]:
    e = cls(msg)
    print("exc", cls.__name__, "str:", str(e), "is RedisError:", isinstance(e, exc.RedisError))

# 6. encoder behaviour (import path moved across majors; try both)
try:
    from redis.connection import Encoder
except ImportError:
    from redis._parsers.encoders import Encoder  # type: ignore

enc = Encoder(encoding="utf-8", encoding_errors="strict", decode_responses=False)
for label, value in [("str", "hello"), ("unicode", "中文"), ("int", 42), ("float", 1.5), ("bytes", b"raw")]:
    print("encode", label, enc.encode(value))
try:
    enc.encode({"a": 1})
except Exception as e:
    print("encode dict error:", type(e).__name__, str(e))

# 7. client defaults visible offline
defaults = {
    k: pool.connection_kwargs.get(k)
    for k in ("socket_timeout", "socket_connect_timeout", "health_check_interval", "retry_on_timeout")
}
print("pool defaults:", defaults)
print("max connections:", pool.max_connections)

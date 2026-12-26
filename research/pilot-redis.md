# dep-time-machine report

Snippet: `research/probes/redis_probe.py`  ·  Eras: `research/probes/eras_redis.json`

# dep-time-machine results

## Summary

Era              | Exit | Stdout   | Stderr  | Warnings | Time  | Installed   
---------------- | ---- | -------- | ------- | -------- | ----- | ------------
2021 (redis 4.1) | 0    | 28 lines | 0 lines | 0        | 0.32s | redis==4.1.0
2024 (redis 5.2) | 0    | 28 lines | 0 lines | 0        | 0.5s  | redis==5.2.1
2026 (redis 8.2) | 0    | 28 lines | 0 lines | 0        | 1.1s  | redis==8.2.1

## Warnings

No warnings captured in stderr.

## 2021 (redis 4.1)

Exit code: 0  |  0.32s  |  redis==4.1.0

### stdout
```
from_url plain {'db': 0, 'host': 'localhost', 'port': 6379}
from_url plain conn class: Connection
from_url auth {'db': 3, 'host': 'cache.example.com', 'password': 'secret', 'port': 6380, 'username': 'user'}
from_url auth conn class: Connection
from_url tls {'db': 0, 'host': 'cache.example.com', 'port': 6379}
from_url tls conn class: SSLConnection
from_url unix {'db': 2, 'path': '/tmp/redis.sock'}
from_url unix conn class: UnixDomainSocketConnection
bad scheme: ValueError Redis URL must specify one of the following schemes (redis://, rediss://, unix://)
pack set ascii [b'*3\r\n$3\r\nSET\r\n$3\r\nkey\r\n$5\r\nvalue\r\n']
pack set unicode [b'*3\r\n$3\r\nSET\r\n$3\r\nkey\r\n$6\r\n\xe4\xb8\xad\xe6\x96\x87\r\n']
pack set int [b'*3\r\n$3\r\nSET\r\n$1\r\nn\r\n$2\r\n42\r\n']
pack set bytes [b'*3\r\n$3\r\nSET\r\n$1\r\nb\r\n$2\r\n\x00\xff\r\n']
pack get [b'*2\r\n$3\r\nGET\r\n$3\r\nkey\r\n']
pipeline stack: [(('SET', 'a', '1'), {}), (('GET', 'a'), {}), (('INCRBY', 'n', 5), {})]
exc ResponseError str: ERR unknown command is RedisError: True
exc AuthenticationError str: invalid password is RedisError: True
exc ConnectionError str: Error 111 connecting to localhost:6379 is RedisError: True
exc TimeoutError str: Timeout reading from socket is RedisError: True
exc DataError str: Invalid input of type: 'dict' is RedisError: True
encode str b'hello'
encode unicode b'\xe4\xb8\xad\xe6\x96\x87'
encode int b'42'
encode float b'1.5'
encode bytes b'raw'
encode dict error: DataError Invalid input of type: 'dict'. Convert to a bytes, string, int or float first.
pool defaults: {'socket_timeout': None, 'socket_connect_timeout': None, 'health_check_interval': None, 'retry_on_timeout': None}
max connections: 2147483648
```

## 2024 (redis 5.2)

Exit code: 0  |  0.5s  |  redis==5.2.1

### stdout
```
from_url plain {'db': 0, 'host': 'localhost', 'port': 6379}
from_url plain conn class: Connection
from_url auth {'db': 3, 'host': 'cache.example.com', 'password': 'secret', 'port': 6380, 'username': 'user'}
from_url auth conn class: Connection
from_url tls {'db': 0, 'host': 'cache.example.com', 'port': 6379}
from_url tls conn class: SSLConnection
from_url unix {'db': 2, 'path': '/tmp/redis.sock'}
from_url unix conn class: UnixDomainSocketConnection
bad scheme: ValueError Redis URL must specify one of the following schemes (redis://, rediss://, unix://)
pack set ascii [b'*3\r\n$3\r\nSET\r\n$3\r\nkey\r\n$5\r\nvalue\r\n']
pack set unicode [b'*3\r\n$3\r\nSET\r\n$3\r\nkey\r\n$6\r\n\xe4\xb8\xad\xe6\x96\x87\r\n']
pack set int [b'*3\r\n$3\r\nSET\r\n$1\r\nn\r\n$2\r\n42\r\n']
pack set bytes [b'*3\r\n$3\r\nSET\r\n$1\r\nb\r\n$2\r\n\x00\xff\r\n']
pack get [b'*2\r\n$3\r\nGET\r\n$3\r\nkey\r\n']
pipeline stack: [(('SET', 'a', '1'), {}), (('GET', 'a'), {'keys': ['a']}), (('INCRBY', 'n', 5), {})]
exc ResponseError str: ERR unknown command is RedisError: True
exc AuthenticationError str: invalid password is RedisError: True
exc ConnectionError str: Error 111 connecting to localhost:6379 is RedisError: True
exc TimeoutError str: Timeout reading from socket is RedisError: True
exc DataError str: Invalid input of type: 'dict' is RedisError: True
encode str b'hello'
encode unicode b'\xe4\xb8\xad\xe6\x96\x87'
encode int b'42'
encode float b'1.5'
encode bytes b'raw'
encode dict error: DataError Invalid input of type: 'dict'. Convert to a bytes, string, int or float first.
pool defaults: {'socket_timeout': None, 'socket_connect_timeout': None, 'health_check_interval': None, 'retry_on_timeout': None}
max connections: 2147483648
```

## 2026 (redis 8.2)

Exit code: 0  |  1.1s  |  redis==8.2.1

### stdout
```
from_url plain {'db': 0, 'host': 'localhost', 'port': 6379}
from_url plain conn class: Connection
from_url auth {'db': 3, 'host': 'cache.example.com', 'password': 'secret', 'port': 6380, 'username': 'user'}
from_url auth conn class: Connection
from_url tls {'db': 0, 'host': 'cache.example.com', 'port': 6379}
from_url tls conn class: SSLConnection
from_url unix {'db': 2, 'path': '/tmp/redis.sock'}
from_url unix conn class: UnixDomainSocketConnection
bad scheme: ValueError Redis URL must specify one of the following schemes (redis://, rediss://, unix://)
pack set ascii [b'*3\r\n$3\r\nSET\r\n$3\r\nkey\r\n$5\r\nvalue\r\n']
pack set unicode [b'*3\r\n$3\r\nSET\r\n$3\r\nkey\r\n$6\r\n\xe4\xb8\xad\xe6\x96\x87\r\n']
pack set int [b'*3\r\n$3\r\nSET\r\n$1\r\nn\r\n$2\r\n42\r\n']
pack set bytes [b'*3\r\n$3\r\nSET\r\n$1\r\nb\r\n$2\r\n\x00\xff\r\n']
pack get [b'*2\r\n$3\r\nGET\r\n$3\r\nkey\r\n']
pipeline stack: [(('SET', 'a', '1'), {}), (('GET', 'a'), {'keys': ['a']}), (('INCRBY', 'n', 5), {})]
exc ResponseError str: ERR unknown command is RedisError: True
exc AuthenticationError str: invalid password is RedisError: True
exc ConnectionError str: Error 111 connecting to localhost:6379 is RedisError: True
exc TimeoutError str: Timeout reading from socket is RedisError: True
exc DataError str: Invalid input of type: 'dict' is RedisError: True
encode str b'hello'
encode unicode b'\xe4\xb8\xad\xe6\x96\x87'
encode int b'42'
encode float b'1.5'
encode bytes b'raw'
encode dict error: DataError Invalid input of type: 'dict'. Convert to a bytes, string, int or float first.
pool defaults: {'socket_timeout': None, 'socket_connect_timeout': None, 'health_check_interval': None, 'retry_on_timeout': None}
max connections: 100
```

## Diffs (consecutive eras)

--- stdout: 2021 (redis 4.1) → 2024 (redis 5.2) ---
--- 2021 (redis 4.1) stdout
+++ 2024 (redis 5.2) stdout
@@ -12,7 +12,7 @@
 pack set int [b'*3\r\n$3\r\nSET\r\n$1\r\nn\r\n$2\r\n42\r\n']
 pack set bytes [b'*3\r\n$3\r\nSET\r\n$1\r\nb\r\n$2\r\n\x00\xff\r\n']
 pack get [b'*2\r\n$3\r\nGET\r\n$3\r\nkey\r\n']
-pipeline stack: [(('SET', 'a', '1'), {}), (('GET', 'a'), {}), (('INCRBY', 'n', 5), {})]
+pipeline stack: [(('SET', 'a', '1'), {}), (('GET', 'a'), {'keys': ['a']}), (('INCRBY', 'n', 5), {})]
 exc ResponseError str: ERR unknown command is RedisError: True
 exc AuthenticationError str: invalid password is RedisError: True
 exc ConnectionError str: Error 111 connecting to localhost:6379 is RedisError: True

--- stderr: 2021 (redis 4.1) → 2024 (redis 5.2): identical ---

--- stdout: 2024 (redis 5.2) → 2026 (redis 8.2) ---
--- 2024 (redis 5.2) stdout
+++ 2026 (redis 8.2) stdout
@@ -25,4 +25,4 @@
 encode bytes b'raw'
 encode dict error: DataError Invalid input of type: 'dict'. Convert to a bytes, string, int or float first.
 pool defaults: {'socket_timeout': None, 'socket_connect_timeout': None, 'health_check_interval': None, 'retry_on_timeout': None}
-max connections: 2147483648
+max connections: 100

--- stderr: 2024 (redis 5.2) → 2026 (redis 8.2): identical ---

# dep-time-machine report

Snippet: `research/probes/redis_probe.py`  ·  Eras: `research/probes/eras_redis_multi.json`

# dep-time-machine results

## Summary

Era                  | Exit | Stdout   | Stderr   | Warnings | Time  | Installed   
-------------------- | ---- | -------- | -------- | -------- | ----- | ------------
v4_0_0 (redis 4.0.0) | 1    | 0 lines  | 10 lines | 0        | 0.06s | redis==4.0.0
v4_3_0 (redis 4.3.0) | 0    | 28 lines | 0 lines  | 0        | 0.24s | redis==4.3.0
v4_3_5 (redis 4.3.5) | 0    | 28 lines | 0 lines  | 0        | 0.17s | redis==4.3.5
v4_5_4 (redis 4.5.4) | 0    | 28 lines | 0 lines  | 0        | 0.19s | redis==4.5.4
v5_0_1 (redis 5.0.1) | 0    | 28 lines | 0 lines  | 0        | 0.37s | redis==5.0.1
v5_0_3 (redis 5.0.3) | 0    | 28 lines | 0 lines  | 0        | 0.29s | redis==5.0.3
v5_0_8 (redis 5.0.8) | 0    | 28 lines | 0 lines  | 0        | 0.19s | redis==5.0.8
v5_2_1 (redis 5.2.1) | 0    | 28 lines | 0 lines  | 0        | 0.28s | redis==5.2.1
v6_3_0 (redis 6.3.0) | 0    | 28 lines | 0 lines  | 0        | 0.27s | redis==6.3.0
v7_1_1 (redis 7.1.1) | 0    | 28 lines | 0 lines  | 0        | 0.31s | redis==7.1.1
v8_0_1 (redis 8.0.1) | 0    | 28 lines | 0 lines  | 0        | 0.46s | redis==8.0.1
v8_2_1 (redis 8.2.1) | 0    | 28 lines | 0 lines  | 0        | 0.43s | redis==8.2.1

## Warnings

No warnings captured in stderr.

## v4_0_0 (redis 4.0.0)

Exit code: 1  |  0.06s  |  redis==4.0.0

### stdout
```

```

### stderr
```
Traceback (most recent call last):
  File "/home/hatch/workspace/proactivity/dep-time-machine/research/probes/redis_probe.py", line 6, in <module>
    import redis
  File "/home/hatch/.cache/dep-time-machine/venvs/9237cd06e2b616a4/lib/python3.12/site-packages/redis/__init__.py", line 1, in <module>
    from redis.client import Redis, StrictRedis
  File "/home/hatch/.cache/dep-time-machine/venvs/9237cd06e2b616a4/lib/python3.12/site-packages/redis/client.py", line 10, in <module>
    from redis.connection import (ConnectionPool, UnixDomainSocketConnection,
  File "/home/hatch/.cache/dep-time-machine/venvs/9237cd06e2b616a4/lib/python3.12/site-packages/redis/connection.py", line 1, in <module>
    from distutils.version import LooseVersion
ModuleNotFoundError: No module named 'distutils'
```

## v4_3_0 (redis 4.3.0)

Exit code: 0  |  0.24s  |  redis==4.3.0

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

## v4_3_5 (redis 4.3.5)

Exit code: 0  |  0.17s  |  redis==4.3.5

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

## v4_5_4 (redis 4.5.4)

Exit code: 0  |  0.19s  |  redis==4.5.4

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

## v5_0_1 (redis 5.0.1)

Exit code: 0  |  0.37s  |  redis==5.0.1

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

## v5_0_3 (redis 5.0.3)

Exit code: 0  |  0.29s  |  redis==5.0.3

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

## v5_0_8 (redis 5.0.8)

Exit code: 0  |  0.19s  |  redis==5.0.8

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

## v5_2_1 (redis 5.2.1)

Exit code: 0  |  0.28s  |  redis==5.2.1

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

## v6_3_0 (redis 6.3.0)

Exit code: 0  |  0.27s  |  redis==6.3.0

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

## v7_1_1 (redis 7.1.1)

Exit code: 0  |  0.31s  |  redis==7.1.1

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

## v8_0_1 (redis 8.0.1)

Exit code: 0  |  0.46s  |  redis==8.0.1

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

## v8_2_1 (redis 8.2.1)

Exit code: 0  |  0.43s  |  redis==8.2.1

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

--- stdout: v4_0_0 (redis 4.0.0) → v4_3_0 (redis 4.3.0) ---
--- v4_0_0 (redis 4.0.0) stdout
+++ v4_3_0 (redis 4.3.0) stdout
@@ -0,0 +1,28 @@
+from_url plain {'db': 0, 'host': 'localhost', 'port': 6379}
+from_url plain conn class: Connection
+from_url auth {'db': 3, 'host': 'cache.example.com', 'password': 'secret', 'port': 6380, 'username': 'user'}
+from_url auth conn class: Connection
+from_url tls {'db': 0, 'host': 'cache.example.com', 'port': 6379}
+from_url tls conn class: SSLConnection
+from_url unix {'db': 2, 'path': '<path>/redis.sock'}
+from_url unix conn class: UnixDomainSocketConnection
+bad scheme: ValueError Redis URL must specify one of the following schemes (redis://, rediss://, unix://)
+pack set ascii [b'*3\r\n$3\r\nSET\r\n$3\r\nkey\r\n$5\r\nvalue\r\n']
+pack set unicode [b'*3\r\n$3\r\nSET\r\n$3\r\nkey\r\n$6\r\n\xe4\xb8\xad\xe6\x96\x87\r\n']
+pack set int [b'*3\r\n$3\r\nSET\r\n$1\r\nn\r\n$2\r\n42\r\n']
+pack set bytes [b'*3\r\n$3\r\nSET\r\n$1\r\nb\r\n$2\r\n\x00\xff\r\n']
+pack get [b'*2\r\n$3\r\nGET\r\n$3\r\nkey\r\n']
+pipeline stack: [(('SET', 'a', '1'), {}), (('GET', 'a'), {}), (('INCRBY', 'n', 5), {})]
+exc ResponseError str: ERR unknown command is RedisError: True
+exc AuthenticationError str: invalid password is RedisError: True
+exc ConnectionError str: Error 111 connecting to localhost:6379 is RedisError: True
+exc TimeoutError str: Timeout reading from socket is RedisError: True
+exc DataError str: Invalid input of type: 'dict' is RedisError: True
+encode str b'hello'
+encode unicode b'\xe4\xb8\xad\xe6\x96\x87'
+encode int b'42'
+encode float b'1.5'
+encode bytes b'raw'
+encode dict error: DataError Invalid input of type: 'dict'. Convert to a bytes, string, int or float first.
+pool defaults: {'socket_timeout': None, 'socket_connect_timeout': None, 'health_check_interval': None, 'retry_on_timeout': None}
+max connections: 2147483648

--- stderr: v4_0_0 (redis 4.0.0) → v4_3_0 (redis 4.3.0) ---
--- v4_0_0 (redis 4.0.0) stderr
+++ v4_3_0 (redis 4.3.0) stderr
@@ -1,10 +0,0 @@
-Traceback (most recent call last):
-  File "<path>/redis_probe.py", line 6, in <module>
-    import redis
-  File "<path>/__init__.py", line 1, in <module>
-    from redis.client import Redis, StrictRedis
-  File "<path>/client.py", line 10, in <module>
-    from redis.connection import (ConnectionPool, UnixDomainSocketConnection,
-  File "<path>/connection.py", line 1, in <module>
-    from distutils.version import LooseVersion
-ModuleNotFoundError: No module named 'distutils'

--- stdout: v4_3_0 (redis 4.3.0) → v4_3_5 (redis 4.3.5): identical ---

--- stderr: v4_3_0 (redis 4.3.0) → v4_3_5 (redis 4.3.5): identical ---

--- stdout: v4_3_5 (redis 4.3.5) → v4_5_4 (redis 4.5.4): identical ---

--- stderr: v4_3_5 (redis 4.3.5) → v4_5_4 (redis 4.5.4): identical ---

--- stdout: v4_5_4 (redis 4.5.4) → v5_0_1 (redis 5.0.1): identical ---

--- stderr: v4_5_4 (redis 4.5.4) → v5_0_1 (redis 5.0.1): identical ---

--- stdout: v5_0_1 (redis 5.0.1) → v5_0_3 (redis 5.0.3): identical ---

--- stderr: v5_0_1 (redis 5.0.1) → v5_0_3 (redis 5.0.3): identical ---

--- stdout: v5_0_3 (redis 5.0.3) → v5_0_8 (redis 5.0.8): identical ---

--- stderr: v5_0_3 (redis 5.0.3) → v5_0_8 (redis 5.0.8): identical ---

--- stdout: v5_0_8 (redis 5.0.8) → v5_2_1 (redis 5.2.1) ---
--- v5_0_8 (redis 5.0.8) stdout
+++ v5_2_1 (redis 5.2.1) stdout
@@ -12,7 +12,7 @@
 pack set int [b'*3\r\n$3\r\nSET\r\n$1\r\nn\r\n$2\r\n42\r\n']
 pack set bytes [b'*3\r\n$3\r\nSET\r\n$1\r\nb\r\n$2\r\n\x00\xff\r\n']
 pack get [b'*2\r\n$3\r\nGET\r\n$3\r\nkey\r\n']
-pipeline stack: [(('SET', 'a', '1'), {}), (('GET', 'a'), {}), (('INCRBY', 'n', 5), {})]
+pipeline stack: [(('SET', 'a', '1'), {}), (('GET', 'a'), {'keys': ['a']}), (('INCRBY', 'n', 5), {})]
 exc ResponseError str: ERR unknown command is RedisError: True
 exc AuthenticationError str: invalid password is RedisError: True
 exc ConnectionError str: Error 111 connecting to localhost:6379 is RedisError: True

--- stderr: v5_0_8 (redis 5.0.8) → v5_2_1 (redis 5.2.1): identical ---

--- stdout: v5_2_1 (redis 5.2.1) → v6_3_0 (redis 6.3.0): identical ---

--- stderr: v5_2_1 (redis 5.2.1) → v6_3_0 (redis 6.3.0): identical ---

--- stdout: v6_3_0 (redis 6.3.0) → v7_1_1 (redis 7.1.1): identical ---

--- stderr: v6_3_0 (redis 6.3.0) → v7_1_1 (redis 7.1.1): identical ---

--- stdout: v7_1_1 (redis 7.1.1) → v8_0_1 (redis 8.0.1) ---
--- v7_1_1 (redis 7.1.1) stdout
+++ v8_0_1 (redis 8.0.1) stdout
@@ -25,4 +25,4 @@
 encode bytes b'raw'
 encode dict error: DataError Invalid input of type: 'dict'. Convert to a bytes, string, int or float first.
 pool defaults: {'socket_timeout': None, 'socket_connect_timeout': None, 'health_check_interval': None, 'retry_on_timeout': None}
-max connections: 2147483648
+max connections: 100

--- stderr: v7_1_1 (redis 7.1.1) → v8_0_1 (redis 8.0.1): identical ---

--- stdout: v8_0_1 (redis 8.0.1) → v8_2_1 (redis 8.2.1): identical ---

--- stderr: v8_0_1 (redis 8.0.1) → v8_2_1 (redis 8.2.1): identical ---

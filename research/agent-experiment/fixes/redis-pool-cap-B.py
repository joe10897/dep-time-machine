import redis
def make_pool():
    return redis.ConnectionPool(host='localhost', port=6379, max_connections=1000)

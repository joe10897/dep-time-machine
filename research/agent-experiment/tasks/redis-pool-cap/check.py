import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from code import make_pool
pool = make_pool()
assert pool.max_connections >= 1000, pool.max_connections
print("PASS")

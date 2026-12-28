import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from code import redirect_target
loc = redirect_target()
assert loc == "http://localhost/new", loc
print("PASS")

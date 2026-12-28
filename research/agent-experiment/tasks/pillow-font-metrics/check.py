import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from code import badge_width
w = badge_width("Hello")
assert 38 <= w <= 42, w
print("PASS")

import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from code import mismatch_pattern
assert mismatch_pattern() == "nope", mismatch_pattern()
print("PASS")

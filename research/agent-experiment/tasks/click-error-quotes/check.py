import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from code import unknown_option_hint
assert unknown_option_hint() == "unknown option, try --help", unknown_option_hint()
print("PASS")

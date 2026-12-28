import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from code import parse_llm_output
assert parse_llm_output('{"a": 1}') == {"a": 1}
assert parse_llm_output("not json at all") == {"raw": "not json at all"}, parse_llm_output("not json at all")
print("PASS")

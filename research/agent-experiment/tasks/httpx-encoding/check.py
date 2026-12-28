import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from code import search_url
url = search_url("a b&c")
assert url == "https://example.com/search?q=a%20b%26c", url
print("PASS")

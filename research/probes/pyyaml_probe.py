"""Probe: pyyaml behaviour across eras (offline, deterministic)."""
import yaml

# 1. basic load types
doc = yaml.safe_load("name: ada\nage: 36\nadmin: true\nscore: 9.5\ntags: [a, b]\nnothing: null\n")
print("loaded:", sorted(doc.items()))

# 2. YAML 1.1 booleans (on/off/yes/no) - classic drift area
print("booleans:", yaml.safe_load("a: on\nb: off\nc: yes\nd: no\ne: True\nf: FALSE\n"))

# 3. dump formatting
print("dump:", repr(yaml.safe_dump({"b": 2, "a": [1, 2]}, sort_keys=True)))
print("dump flow:", repr(yaml.safe_dump({"a": {"x": 1}}, default_flow_style=True)))

# 4. dates / timestamps
print("date type:", type(yaml.safe_load("d: 2024-01-15\n")["d"]).__name__, yaml.safe_load("d: 2024-01-15\n")["d"])

# 5. anchors and merge keys
merged = yaml.safe_load("base: &b\n  x: 1\n  y: 2\nchild:\n  <<: *b\n  y: 3\n")
print("merged:", sorted(merged["child"].items()))

# 6. duplicate keys
print("dup keys:", yaml.safe_load("a: 1\na: 2\n"))

# 7. invalid YAML error path
try:
    yaml.safe_load("a: [1,\n")
    print("bad yaml: no error")
except Exception as exc:
    print("bad yaml raises:", type(exc).__name__, str(exc).splitlines()[0][:80])

# 8. octal / sexagesimal-ish numbers
print("numbers:", yaml.safe_load("a: 0o17\nb: 017\nc: 1_000\nd: .inf\n"))

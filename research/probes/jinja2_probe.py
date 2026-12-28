"""Probe: jinja2 behaviour across eras (offline, deterministic)."""
from jinja2 import Environment, StrictUndefined, Template


def show(label, fn):
    try:
        print(label, repr(fn()))
    except Exception as exc:
        print(label, type(exc).__name__, str(exc))


env = Environment()
# 1. basic render + filters
show("render:", lambda: env.from_string("Hello {{ name|upper }}!").render(name="ada"))
show("sort filter:", lambda: env.from_string("{{ xs|sort }}").render(xs=[3, 1, 2]))
show("dictsort:", lambda: env.from_string("{{ d|dictsort }}").render(d={"B": 1, "a": 2}))
show("tojson:", lambda: env.from_string("{{ d|tojson }}").render(d={"b": 1, "a": "<x>"}))
show("urlencode:", lambda: env.from_string("{{ 'a b&c'|urlencode }}").render())
show("filesizeformat:", lambda: env.from_string("{{ 1234567|filesizeformat }}").render())
# 2. undefined behaviour: default vs strict
show("undefined default:", lambda: env.from_string("[{{ missing }}]").render())
show("undefined attr:", lambda: env.from_string("{{ missing.attr }}").render())
strict = Environment(undefined=StrictUndefined)
show("undefined strict:", lambda: strict.from_string("{{ missing }}").render())
# 3. autoescape
esc = Environment(autoescape=True)
show("autoescape:", lambda: esc.from_string("{{ x }}").render(x="<b>&"))
show("safe filter:", lambda: esc.from_string("{{ x|safe }}").render(x="<b>"))
# 4. syntax error path
show("syntax error:", lambda: env.from_string("{% if %}x"))
# 5. whitespace + loop metadata
show("loop:", lambda: env.from_string("{% for i in [10,20] %}{{ loop.index }}:{{ i }}:{{ loop.last }};{% endfor %}").render())
show("whitespace:", lambda: repr(env.from_string("a  \n  {{- 'b' -}}  \n  c").render()))
# 6. division / math semantics
show("math:", lambda: env.from_string("{{ 7 // 2 }} {{ 7 % 2 }} {{ 2 ** 10 }}").render())

# dep-time-machine report

Snippet: `research/probes/attrs_probe.py`  ·  Eras: `research/probes/eras_attrs.json`

# dep-time-machine results

## Summary

Era                 | Exit | Stdout   | Stderr  | Warnings | Time  | Installed    
------------------- | ---- | -------- | ------- | -------- | ----- | -------------
2021 (attrs 21.4.0) | 0    | 14 lines | 0 lines | 0        | 0.07s | attrs==21.4.0
2024 (attrs 24.3.0) | 0    | 14 lines | 0 lines | 0        | 0.07s | attrs==24.3.0
2026 (attrs 26.1.0) | 0    | 14 lines | 0 lines | 0        | 0.07s | attrs==26.1.0

## Warnings

No warnings captured in stderr.

## 2021 (attrs 21.4.0)

Exit code: 0  |  0.07s  |  attrs==21.4.0

### stdout
```
repr: 'Point(x=1, y=2)'
eq: True
asdict: {'x': 1, 'y': 2, '_secret': 'shh'}
evolve: Point(x=1, y=9)
validator error: TypeError ("'x' must be <class 'int'> (got 'notanint' that is a <class 'str'>).", Attribute(name='x', default=NOTHING, validator=<instance_of validator for type <class 'int'>>, repr=True, eq=True, eq_key=None, order=True, order_key=None, hash=None, init=True, metadata=mappingproxy({}), type=<class 'int'>, converter=None, kw_only=False, inherited=False, on_setattr=None), <class 'int'>, 'notanint')
missing arg: TypeError Point.__init__() missing 1 required positional argument: 'x'
unknown arg: TypeError Point.__init__() got an unexpected keyword argument 'zzz'
frozen hash: True
frozen mutate: FrozenInstanceError 
order: [Item(rank=1), Item(rank=2)]
converter: Bag(items=[], count=5)
factory isolation: False
field names: ['x', 'y', '_secret']
has attrs module define: True
```

## 2024 (attrs 24.3.0)

Exit code: 0  |  0.07s  |  attrs==24.3.0

### stdout
```
repr: 'Point(x=1, y=2)'
eq: True
asdict: {'x': 1, 'y': 2, '_secret': 'shh'}
evolve: Point(x=1, y=9)
validator error: TypeError ("'x' must be <class 'int'> (got 'notanint' that is a <class 'str'>).", Attribute(name='x', default=NOTHING, validator=<instance_of validator for type <class 'int'>>, repr=True, eq=True, eq_key=None, order=True, order_key=None, hash=None, init=True, metadata=mappingproxy({}), type=<class 'int'>, converter=None, kw_only=False, inherited=False, on_setattr=None, alias='x'), <class 'int'>, 'notanint')
missing arg: TypeError Point.__init__() missing 1 required positional argument: 'x'
unknown arg: TypeError Point.__init__() got an unexpected keyword argument 'zzz'
frozen hash: True
frozen mutate: FrozenInstanceError 
order: [Item(rank=1), Item(rank=2)]
converter: Bag(items=[], count=5)
factory isolation: False
field names: ['x', 'y', '_secret']
has attrs module define: True
```

## 2026 (attrs 26.1.0)

Exit code: 0  |  0.07s  |  attrs==26.1.0

### stdout
```
repr: 'Point(x=1, y=2)'
eq: True
asdict: {'x': 1, 'y': 2, '_secret': 'shh'}
evolve: Point(x=1, y=9)
validator error: TypeError ("'x' must be <class 'int'> (got 'notanint' that is a <class 'str'>).", Attribute(name='x', default=NOTHING, validator=<instance_of validator for type <class 'int'>>, repr=True, eq=True, eq_key=None, order=True, order_key=None, hash=None, init=True, metadata=mappingproxy({}), type=<class 'int'>, converter=None, kw_only=False, inherited=False, on_setattr=None, alias='x'), <class 'int'>, 'notanint')
missing arg: TypeError Point.__init__() missing 1 required positional argument: 'x'
unknown arg: TypeError Point.__init__() got an unexpected keyword argument 'zzz'
frozen hash: True
frozen mutate: FrozenInstanceError can't set attribute
order: [Item(rank=1), Item(rank=2)]
converter: Bag(items=[], count=5)
factory isolation: False
field names: ['x', 'y', '_secret']
has attrs module define: True
```

## Diffs (consecutive eras)

--- stdout: 2021 (attrs 21.4.0) → 2024 (attrs 24.3.0) ---
--- 2021 (attrs 21.4.0) stdout
+++ 2024 (attrs 24.3.0) stdout
@@ -2,7 +2,7 @@
 eq: True
 asdict: {'x': 1, 'y': 2, '_secret': 'shh'}
 evolve: Point(x=1, y=9)
-validator error: TypeError ("'x' must be <class 'int'> (got 'notanint' that is a <class 'str'>).", Attribute(name='x', default=NOTHING, validator=<instance_of validator for type <class 'int'>>, repr=True, eq=True, eq_key=None, order=True, order_key=None, hash=None, init=True, metadata=mappingproxy({}), type=<class 'int'>, converter=None, kw_only=False, inherited=False, on_setattr=None), <class 'int'>, 'notanint')
+validator error: TypeError ("'x' must be <class 'int'> (got 'notanint' that is a <class 'str'>).", Attribute(name='x', default=NOTHING, validator=<instance_of validator for type <class 'int'>>, repr=True, eq=True, eq_key=None, order=True, order_key=None, hash=None, init=True, metadata=mappingproxy({}), type=<class 'int'>, converter=None, kw_only=False, inherited=False, on_setattr=None, alias='x'), <class 'int'>, 'notanint')
 missing arg: TypeError Point.__init__() missing 1 required positional argument: 'x'
 unknown arg: TypeError Point.__init__() got an unexpected keyword argument 'zzz'
 frozen hash: True

--- stderr: 2021 (attrs 21.4.0) → 2024 (attrs 24.3.0): identical ---

--- stdout: 2024 (attrs 24.3.0) → 2026 (attrs 26.1.0) ---
--- 2024 (attrs 24.3.0) stdout
+++ 2026 (attrs 26.1.0) stdout
@@ -6,7 +6,7 @@
 missing arg: TypeError Point.__init__() missing 1 required positional argument: 'x'
 unknown arg: TypeError Point.__init__() got an unexpected keyword argument 'zzz'
 frozen hash: True
-frozen mutate: FrozenInstanceError 
+frozen mutate: FrozenInstanceError can't set attribute
 order: [Item(rank=1), Item(rank=2)]
 converter: Bag(items=[], count=5)
 factory isolation: False

--- stderr: 2024 (attrs 24.3.0) → 2026 (attrs 26.1.0): identical ---

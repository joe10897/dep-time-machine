# dep-time-machine report

Snippet: `research/probes/matplotlib_probe.py`  ·  Eras: `research/probes/eras_matplotlib.json`

# dep-time-machine results

## Summary

Era                                                                        | Exit | Stdout   | Stderr   | Warnings | Time  | Installed         
-------------------------------------------------------------------------- | ---- | -------- | -------- | -------- | ----- | ------------------
2021 (matplotlib 3.7.3 (earliest cp312; 2021 3.5.1 uninstallable on 3.12)) | 0    | 13 lines | 8 lines  | 3        | 2.93s | matplotlib==3.7.3 
2024 (matplotlib 3.10.0)                                                   | 0    | 13 lines | 12 lines | 5        | 2.7s  | matplotlib==3.10.0
2026 (matplotlib 3.11.2)                                                   | 0    | 13 lines | 0 lines  | 0        | 2.88s | matplotlib==3.11.2

## Warnings

- 2021 (matplotlib 3.7.3 (earliest cp312; 2021 3.5.1 uninstallable on 3.12)): 3 warning(s) (PyparsingDeprecationWarning x3)
  - PyparsingDeprecationWarning: 'parseString' deprecated - use 'parse_string'
  - PyparsingDeprecationWarning: 'resetCache' deprecated - use 'reset_cache'
  - PyparsingDeprecationWarning: 'enablePackrat' deprecated - use 'enable_packrat'
- 2024 (matplotlib 3.10.0): 5 warning(s) (DeprecationWarning x1, PyparsingDeprecationWarning x4)
  - PyparsingDeprecationWarning: 'oneOf' deprecated - use 'one_of'
  - PyparsingDeprecationWarning: 'parseString' deprecated - use 'parse_string'
  - PyparsingDeprecationWarning: 'resetCache' deprecated - use 'reset_cache'
  - PyparsingDeprecationWarning: 'enablePackrat' deprecated - use 'enable_packrat'
  - DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare in...
- 2026 (matplotlib 3.11.2): no warnings
- New in 2024 (matplotlib 3.10.0): DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integ
- New in 2024 (matplotlib 3.10.0): PyparsingDeprecationWarning: 'oneOf' deprecated - use 'one_of'
- Gone in 2026 (matplotlib 3.11.2): DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integ
- Gone in 2026 (matplotlib 3.11.2): PyparsingDeprecationWarning: 'enablePackrat' deprecated - use 'enable_packrat'
- Gone in 2026 (matplotlib 3.11.2): PyparsingDeprecationWarning: 'oneOf' deprecated - use 'one_of'
- Gone in 2026 (matplotlib 3.11.2): PyparsingDeprecationWarning: 'parseString' deprecated - use 'parse_string'
- Gone in 2026 (matplotlib 3.11.2): PyparsingDeprecationWarning: 'resetCache' deprecated - use 'reset_cache'

## 2021 (matplotlib 3.7.3 (earliest cp312; 2021 3.5.1 uninstallable on 3.12))

Exit code: 0  |  2.93s  |  matplotlib==3.7.3

### stdout
```
rc figsize/dpi: ([6.4, 4.8], 100.0, 'figure')
rc font: (['sans-serif'], 10.0)
rc prop_cycle: ['#1f77b4', '#ff7f0e', '#2ca02c']
rc grid/spines: (False, True, True)
autoscale: ((-0.1, 2.1), (-0.2, 4.2))
ticks: ([-0.25, 0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25], [-0.5, 0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5])
text extent: (68.3, 14.0)
render: ((480, 640, 4), 252.42, 489)
viridis mid: (0.1276, 0.5669, 0.5506, 1.0)
to_hex: '#1f77b4'
bad color: ValueError Invalid RGBA argument: 'not-a-color'
ticker format: AttributeError 'NoneType' object has no attribute 'get_view_interval'
date num: 18629.5
```

### stderr
```
/home/hatch/.cache/dep-time-machine/venvs/89d8c8b36d7f0320/lib/python3.12/site-packages/matplotlib/_fontconfig_pattern.py:88: PyparsingDeprecationWarning: 'parseString' deprecated - use 'parse_string'
  parse = parser.parseString(pattern)
/home/hatch/.cache/dep-time-machine/venvs/89d8c8b36d7f0320/lib/python3.12/site-packages/matplotlib/_fontconfig_pattern.py:92: PyparsingDeprecationWarning: 'resetCache' deprecated - use 'reset_cache'
  parser.resetCache()
/home/hatch/.cache/dep-time-machine/venvs/89d8c8b36d7f0320/lib/python3.12/site-packages/matplotlib/_mathtext.py:30: PyparsingDeprecationWarning: 'enablePackrat' deprecated - use 'enable_packrat'
  ParserElement.enablePackrat()
In /home/hatch/.cache/dep-time-machine/venvs/89d8c8b36d7f0320/lib/python3.12/site-packages/matplotlib/mpl-data/stylelib/classic.mplstyle: 'parseString' deprecated - use 'parse_string'
In /home/hatch/.cache/dep-time-machine/venvs/89d8c8b36d7f0320/lib/python3.12/site-packages/matplotlib/mpl-data/stylelib/classic.mplstyle: 'resetCache' deprecated - use 'reset_cache'
```

## 2024 (matplotlib 3.10.0)

Exit code: 0  |  2.7s  |  matplotlib==3.10.0

### stdout
```
rc figsize/dpi: ([6.4, 4.8], 100.0, 'figure')
rc font: (['sans-serif'], 10.0)
rc prop_cycle: ['#1f77b4', '#ff7f0e', '#2ca02c']
rc grid/spines: (False, True, True)
autoscale: ((-0.1, 2.1), (-0.2, 4.2))
ticks: ([-0.25, 0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25], [-0.5, 0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5])
text extent: (68.3, 14.0)
render: ((480, 640, 4), 252.42, 489)
viridis mid: (0.1276, 0.5669, 0.5506, 1.0)
to_hex: '#1f77b4'
bad color: ValueError Invalid RGBA argument: 'not-a-color'
ticker format: AttributeError 'NoneType' object has no attribute 'get_view_interval'
date num: 18629.5
```

### stderr
```
/home/hatch/.cache/dep-time-machine/venvs/37c8d4b74ac2174f/lib/python3.12/site-packages/matplotlib/_fontconfig_pattern.py:64: PyparsingDeprecationWarning: 'oneOf' deprecated - use 'one_of'
  prop = Group((name + Suppress("=") + comma_separated(value)) | oneOf(_CONSTANTS))
/home/hatch/.cache/dep-time-machine/venvs/37c8d4b74ac2174f/lib/python3.12/site-packages/matplotlib/_fontconfig_pattern.py:85: PyparsingDeprecationWarning: 'parseString' deprecated - use 'parse_string'
  parse = parser.parseString(pattern)
/home/hatch/.cache/dep-time-machine/venvs/37c8d4b74ac2174f/lib/python3.12/site-packages/matplotlib/_fontconfig_pattern.py:89: PyparsingDeprecationWarning: 'resetCache' deprecated - use 'reset_cache'
  parser.resetCache()
/home/hatch/.cache/dep-time-machine/venvs/37c8d4b74ac2174f/lib/python3.12/site-packages/matplotlib/_mathtext.py:45: PyparsingDeprecationWarning: 'enablePackrat' deprecated - use 'enable_packrat'
  ParserElement.enablePackrat()
In /home/hatch/.cache/dep-time-machine/venvs/37c8d4b74ac2174f/lib/python3.12/site-packages/matplotlib/mpl-data/stylelib/classic.mplstyle: 'parseString' deprecated - use 'parse_string'
In /home/hatch/.cache/dep-time-machine/venvs/37c8d4b74ac2174f/lib/python3.12/site-packages/matplotlib/mpl-data/stylelib/classic.mplstyle: 'resetCache' deprecated - use 'reset_cache'
/home/hatch/.cache/dep-time-machine/venvs/37c8d4b74ac2174f/lib/python3.12/site-packages/matplotlib/dates.py:328: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`). Please use a specific unit instead.
  NaT_int = np.datetime64('NaT').astype(np.int64)
```

## 2026 (matplotlib 3.11.2)

Exit code: 0  |  2.88s  |  matplotlib==3.11.2

### stdout
```
rc figsize/dpi: ([6.4, 4.8], 100.0, 'figure')
rc font: (['sans-serif'], 10.0)
rc prop_cycle: [(0.1216, 0.4667, 0.7059), (1.0, 0.498, 0.0549), (0.1725, 0.6275, 0.1725)]
rc grid/spines: (False, True, True)
autoscale: ((-0.1, 2.1), (-0.2, 4.2))
ticks: ([-0.25, 0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25], [-0.5, 0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5])
text extent: (69.8, 14.3)
render: ((480, 640, 4), 252.42, 515)
viridis mid: (0.1276, 0.5669, 0.5506, 1.0)
to_hex: '#1f77b4'
bad color: ValueError Invalid RGBA argument: 'not-a-color'
ticker format: AttributeError 'NoneType' object has no attribute 'get_view_interval'
date num: 18629.5
```

## Diffs (consecutive eras)

--- stdout: 2021 (matplotlib 3.7.3 (earliest cp312; 2021 3.5.1 uninstallable on 3.12)) → 2024 (matplotlib 3.10.0): identical ---

--- stderr: 2021 (matplotlib 3.7.3 (earliest cp312; 2021 3.5.1 uninstallable on 3.12)) → 2024 (matplotlib 3.10.0) ---
--- 2021 (matplotlib 3.7.3 (earliest cp312; 2021 3.5.1 uninstallable on 3.12)) stderr
+++ 2024 (matplotlib 3.10.0) stderr
@@ -1,8 +1,12 @@
-<path>:88: PyparsingDeprecationWarning: 'parseString' deprecated - use 'parse_string'
+<path>:64: PyparsingDeprecationWarning: 'oneOf' deprecated - use 'one_of'
+  prop = Group((name + Suppress("=") + comma_separated(value)) | oneOf(_CONSTANTS))
+<path>:85: PyparsingDeprecationWarning: 'parseString' deprecated - use 'parse_string'
   parse = parser.parseString(pattern)
-<path>:92: PyparsingDeprecationWarning: 'resetCache' deprecated - use 'reset_cache'
+<path>:89: PyparsingDeprecationWarning: 'resetCache' deprecated - use 'reset_cache'
   parser.resetCache()
-<path>:30: PyparsingDeprecationWarning: 'enablePackrat' deprecated - use 'enable_packrat'
+<path>:45: PyparsingDeprecationWarning: 'enablePackrat' deprecated - use 'enable_packrat'
   ParserElement.enablePackrat()
 In <path>/classic.mplstyle: 'parseString' deprecated - use 'parse_string'
 In <path>/classic.mplstyle: 'resetCache' deprecated - use 'reset_cache'
+<path>:328: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`). Please use a specific unit instead.
+  NaT_int = np.datetime64('NaT').astype(np.int64)

--- stdout: 2024 (matplotlib 3.10.0) → 2026 (matplotlib 3.11.2) ---
--- 2024 (matplotlib 3.10.0) stdout
+++ 2026 (matplotlib 3.11.2) stdout
@@ -1,11 +1,11 @@
 rc figsize/dpi: ([6.4, 4.8], 100.0, 'figure')
 rc font: (['sans-serif'], 10.0)
-rc prop_cycle: ['#1f77b4', '#ff7f0e', '#2ca02c']
+rc prop_cycle: [(0.1216, 0.4667, 0.7059), (1.0, 0.498, 0.0549), (0.1725, 0.6275, 0.1725)]
 rc grid/spines: (False, True, True)
 autoscale: ((-0.1, 2.1), (-0.2, 4.2))
 ticks: ([-0.25, 0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25], [-0.5, 0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5])
-text extent: (68.3, 14.0)
-render: ((480, 640, 4), 252.42, 489)
+text extent: (69.8, 14.3)
+render: ((480, 640, 4), 252.42, 515)
 viridis mid: (0.1276, 0.5669, 0.5506, 1.0)
 to_hex: '#1f77b4'
 bad color: ValueError Invalid RGBA argument: 'not-a-color'

--- stderr: 2024 (matplotlib 3.10.0) → 2026 (matplotlib 3.11.2) ---
--- 2024 (matplotlib 3.10.0) stderr
+++ 2026 (matplotlib 3.11.2) stderr
@@ -1,12 +0,0 @@
-<path>:64: PyparsingDeprecationWarning: 'oneOf' deprecated - use 'one_of'
-  prop = Group((name + Suppress("=") + comma_separated(value)) | oneOf(_CONSTANTS))
-<path>:85: PyparsingDeprecationWarning: 'parseString' deprecated - use 'parse_string'
-  parse = parser.parseString(pattern)
-<path>:89: PyparsingDeprecationWarning: 'resetCache' deprecated - use 'reset_cache'
-  parser.resetCache()
-<path>:45: PyparsingDeprecationWarning: 'enablePackrat' deprecated - use 'enable_packrat'
-  ParserElement.enablePackrat()
-In <path>/classic.mplstyle: 'parseString' deprecated - use 'parse_string'
-In <path>/classic.mplstyle: 'resetCache' deprecated - use 'reset_cache'
-<path>:328: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`). Please use a specific unit instead.
-  NaT_int = np.datetime64('NaT').astype(np.int64)

# dep-time-machine report

Snippet: `research/probes/pyyaml_probe.py`  ·  Eras: `research/probes/eras_pyyaml.json`

# dep-time-machine results

## Summary

Era                 | Exit               | Stdout  | Stderr  | Warnings | Time  | Installed    
------------------- | ------------------ | ------- | ------- | -------- | ----- | -------------
2021 (pyyaml 6.0)   | — (INSTALL FAILED) | 0 lines | 0 lines | —        | 0.0s  | pyyaml==6.0  
2024 (pyyaml 6.0.2) | 0                  | 9 lines | 0 lines | 0        | 0.14s | pyyaml==6.0.2
2026 (pyyaml 6.0.5) | 0                  | 9 lines | 0 lines | 0        | 0.19s | pyyaml==6.0.5

## Warnings

No warnings captured in stderr.

## 2021 (pyyaml 6.0)

Install failed:
```
pip install failed:
  error: subprocess-exited-with-error
  
  × Getting requirements to build wheel did not run successfully.
  │ exit code: 1
  ╰─> [68 lines of output]
      /tmp/pip-build-env-8naq0sun/overlay/lib/python3.12/site-packages/wheel/bdist_wheel.py:4: FutureWarning: The 'wheel' package is no longer the canonical location of the 'bdist_wheel' command, and will be removed in a future release. Please update to setuptools v70.1 or later which contains an integrated version of this command.
        warn(
      /tmp/pip-build-env-8naq0sun/overlay/lib/python3.12/site-packages/setuptools/dist.py:765: SetuptoolsDeprecationWarning: License classifiers are deprecated.
      !!
      
              ********************************************************************************
              Please consider removing the following classifiers in favor of a SPDX license expression:
      
              License :: OSI Approved :: MIT License
      
              See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
              ********************************************************************************
      
      !!
        self._finalize_license_expression()
      running egg_info
      writing lib/PyYAML.egg-info/PKG-INFO
      writing dependency_links to lib/PyYAML.egg-info/dependency_links.txt
      writing top-level names to lib/PyYAML.egg-info/top_level.txt
      Traceback (most recent call last):
        File "/tmp/deptime-ihsisj1f/venv-2021/lib/python3.12/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 353, in <module>
          main()
        File "/tmp/deptime-ihsisj1f/venv-2021/lib/python3.12/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 335, in main
          json_out['return_val'] = hook(**hook_input['kwargs'])
                                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        File "/tmp/deptime-ihsisj1f/venv-2021/lib/python3.12/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 118, in get_requires_for_build_wheel
          return hook(config_settings)
                 ^^^^^^^^^^^^^^^^^^^^^
        File "/tmp/pip-build-env-8naq0sun/overlay/lib/python3.12/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
          return self._get_build_requires(config_settings, requirements=[])
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        File "/tmp/pip-build-env-8naq0sun/overlay/lib/python3.12/site-packages/setuptools/build_meta.py", line 301, in _get_build_requires
          self.run_setup()
        File "/tmp/pip-build-env-8naq0sun/overlay/lib/python3.12/site-packages/setuptools/build_meta.py", line 317, in run_setup
          exec(code, locals())  # noqa: S102 # exec is intentional here
          ^^^^^^^^^^^^^^^^^^^^
        File "<string>", line 288, in <module>
        File "/tmp/pip-build-env-8naq0sun/overlay/lib/python3.12/site-packages/setuptools/__init__.py", line 117, in setup
          return distutils.core.setup(**attrs)  # type: ignore[return-value]
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        File "/tmp/pip-build-env-8naq0sun/overlay/lib/python3.12/site-packages/setuptools/_distutils/core.py", line 168, in setup
          return run_commands(dist)
                 ^^^^^^^^^^^^^^^^^^
        File "/tmp/pip-build-env-8naq0sun/overlay/lib/python3.12/site-packages/setuptools/_distutils/core.py", line 184, in run_commands
          dist.run_commands()
        File "/tmp/pip-build-env-8naq0sun/overlay/lib/python3.12/site-packages/setuptools/_distutils/dist.py", line 1028, in run_commands
          self.run_command(cmd)
        File "/tmp/pip-build-env-8naq0sun/overlay/lib/python3.12/site-packages/setuptools/dist.py", line 1106, in run_command
          super().run_command(command)
        File "/tmp/pip-build-env-8naq0sun/overlay/lib/python3.12/site-packages/setuptools/_distutils/dist.py", line 1047, in run_command
          cmd_obj.run()
        File "/tmp/pip-build-env-8naq0sun/overlay/lib/python3.12/site-packages/setuptools/command/egg_info.py", line 342, in run
          self.find_sources()
        File "/tmp/pip-build-env-8naq0sun/overlay/lib/python3.12/site-packages/setuptools/command/egg_info.py", line 350, in find_sources
          mm.run()
        File "/tmp/pip-build-env-8naq0sun/overlay/lib/python3.12/site-packages/setuptools/command/egg_info.py", line 572, in run
          self.add_defaults()
        File "/tmp/pip-build-env-8naq0sun/overlay/lib/python3.12/site-packages/setuptools/command/egg_info.py", line 610, in add_defaults
          sdist.add_defaults(self)
        File "/tmp/pip-build-env-8naq0sun/overlay/lib/python3.12/site-packages/setuptools/command/sdist.py", line 113, in add_defaults
          super().add_defaults()
        File "/tmp/pip-build-env-8naq0sun/overlay/lib/python3.12/site-packages/setuptools/_distutils/command/sdist.py", line 256, in add_defaults
          self._add_defaults_ext()
        File "/tmp/pip-build-env-8naq0sun/overlay/lib/python3.12/site-packages/setuptools/_distutils/command/sdist.py", line 341, in _add_defaults_ext
          self.filelist.extend(build_ext.get_source_files())
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        File "<string>", line 204, in get_source_files
      AttributeError: 'build_ext' object has no attribute 'cython_sources'
      [end of output]
  
  note: This error originates from a subprocess, and is likely not a problem with pip.
error: subprocess-exited-with-error

× Getting requirements to build wheel did not run successfully.
│ exit code: 1
╰─> See above for output.

note: This error originates from a subprocess, and is likely not a problem with pip.
```

## 2024 (pyyaml 6.0.2)

Exit code: 0  |  0.14s  |  pyyaml==6.0.2

### stdout
```
loaded: [('admin', True), ('age', 36), ('name', 'ada'), ('nothing', None), ('score', 9.5), ('tags', ['a', 'b'])]
booleans: {'a': True, 'b': False, 'c': True, 'd': False, 'e': True, 'f': False}
dump: 'a:\n- 1\n- 2\nb: 2\n'
dump flow: '{a: {x: 1}}\n'
date type: date 2024-01-15
merged: [('x', 1), ('y', 3)]
dup keys: {'a': 2}
bad yaml raises: ParserError while parsing a flow node
numbers: {'a': '0o17', 'b': 15, 'c': 1000, 'd': inf}
```

## 2026 (pyyaml 6.0.5)

Exit code: 0  |  0.19s  |  pyyaml==6.0.5

### stdout
```
loaded: [('admin', True), ('age', 36), ('name', 'ada'), ('nothing', None), ('score', 9.5), ('tags', ['a', 'b'])]
booleans: {'a': True, 'b': False, 'c': True, 'd': False, 'e': True, 'f': False}
dump: 'a:\n- 1\n- 2\nb: 2\n'
dump flow: '{a: {x: 1}}\n'
date type: date 2024-01-15
merged: [('x', 1), ('y', 3)]
dup keys: {'a': 2}
bad yaml raises: ParserError while parsing a flow node
numbers: {'a': '0o17', 'b': 15, 'c': 1000, 'd': inf}
```

## Diffs (consecutive eras)

--- 2021 (pyyaml 6.0) → 2024 (pyyaml 6.0.2): skipped (install failed in 2021 (pyyaml 6.0)) ---

--- stdout: 2024 (pyyaml 6.0.2) → 2026 (pyyaml 6.0.5): identical ---

--- stderr: 2024 (pyyaml 6.0.2) → 2026 (pyyaml 6.0.5): identical ---

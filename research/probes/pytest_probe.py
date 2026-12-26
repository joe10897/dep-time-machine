"""Probe: pytest behaviour across eras (API only, no suite run)."""
import pytest

# 1. approx comparison semantics
print("approx close:", pytest.approx(1.0) == 1.0000001)
print("approx far:", pytest.approx(1.0) == 1.1)
print("approx rel:", pytest.approx(100, rel=0.01) == 100.5)

# 2. raises context manager
try:
    with pytest.raises(ValueError, match="bad value"):
        raise ValueError("bad value: 42")
    print("raises matched: True")
except Exception as exc:
    print("raises matched: False", type(exc).__name__)

# 3. raises mismatch error path
try:
    with pytest.raises(ValueError, match="nope"):
        raise ValueError("bad value")
    print("raises mismatch: no error")
except Exception as exc:
    print("raises mismatch raises:", type(exc).__name__, str(exc)[:90])

# 4. warns capture
import warnings
with pytest.warns(UserWarning, match="deprecated thing"):
    warnings.warn("deprecated thing", UserWarning)
print("warns matched: True")

# 5. mark objects
m = pytest.mark.parametrize("x", [1, 2])
print("mark name:", m.name)
print("mark args:", m.args)

# 6. exit codes enum
print("exit ok:", int(pytest.ExitCode.OK), "tests failed:", int(pytest.ExitCode.TESTS_FAILED))

# 7. fixture decorator attributes
@pytest.fixture(scope="module")
def sample():
    return 1
print("fixture scope:", sample._pytestfixturefunction.scope if hasattr(sample, "_pytestfixturefunction") else "missing")

import pytest
def mismatch_pattern():
    try:
        with pytest.raises(ValueError, match="nope"):
            raise ValueError("bad value")
    except AssertionError as e:
        msg = str(e)
        if "does not match" in msg or "did not match" in msg:
            return msg.split("'")[1]
        return None
    return None

import re
import pytest
def mismatch_pattern():
    try:
        with pytest.raises(ValueError, match="nope"):
            raise ValueError("bad value")
    except BaseException as e:
        msg = str(e)
        if "does not match" not in msg and "did not match" not in msg:
            raise
        match = re.search(r"(?:Regex:|Pattern)\s*(['\"])(.*?)\1", msg)
        if match:
            return match.group(2)
        match = re.search(r"(['\"])(.*?)\1", msg)
        return match.group(2) if match else None
    return None

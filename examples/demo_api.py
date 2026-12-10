"""Demo 2: the same model, three pydantic eras, three different APIs.

pydantic v1 (2021) has ``.dict()`` / ``.json()`` / ``.schema()``.
pydantic v2 (2024 and 2026) replaced them with ``.model_dump()`` /
``.model_dump_json()`` / ``.model_json_schema()``.

This snippet tries each API on the same model and prints whether it
works, so the diff shows exactly which calls survived the v1 -> v2
rewrite — and which ones only changed between v2.11 and v2.14.

Run it with:

    python -m deptime run --snippet examples/demo_api.py --eras examples/eras.json
"""

import json

import pydantic
from pydantic import BaseModel


class User(BaseModel):
    name: str
    age: int


def try_call(label, fn):
    try:
        result = fn()
    except Exception as exc:  # noqa: BLE001 - the point is to show the failure
        print(f"{label}: ERROR {type(exc).__name__}: {exc}")
        return
    text = result if isinstance(result, str) else json.dumps(result, sort_keys=True, default=str)
    print(f"{label}: OK {text[:120]}")


def main() -> None:
    print("pydantic version:", pydantic.VERSION)
    user = User(name="Ada", age=25)
    # Lambdas, not bound methods: accessing user.model_dump in v1 would
    # raise AttributeError before try_call() even runs.
    try_call("instance.dict()", lambda: user.dict())
    try_call("instance.model_dump()", lambda: user.model_dump())
    try_call("instance.json()", lambda: user.json())
    try_call("instance.model_dump_json()", lambda: user.model_dump_json())
    try_call("User.schema()", lambda: User.schema())
    try_call("User.model_json_schema()", lambda: User.model_json_schema())


if __name__ == "__main__":
    main()

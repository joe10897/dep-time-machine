"""Demo 4: two more pydantic v1 -> v2 shifts.

Suggested in a comment on the settings demo:

1. ``@validator`` + ``class Config`` (v1) became
   ``@field_validator`` + ``model_config = ConfigDict(...)`` (v2).
2. ``orm_mode = True`` (v1) became ``from_attributes=True`` (v2),
   and ``Model.from_orm(obj)`` became ``Model.model_validate(obj)``.

This snippet tries the v1 style and the v2 style in every era, so
the diff shows which style works, which one only warns, and which
one is gone. The validator normalises a name; the ORM case reads
attributes off a plain object instead of a dict.

Run it with:

    python -m deptime run --snippet examples/demo_migration.py --eras examples/eras.json
"""

import pydantic
from pydantic import BaseModel


class Row:
    """Stand-in for an ORM object: attributes, not dict keys."""

    def __init__(self, name, age):
        self.name = name
        self.age = age


def try_call(label, fn):
    try:
        result = fn()
    except Exception as exc:  # noqa: BLE001 - the point is to show the failure
        print(f"{label}: ERROR {type(exc).__name__}: {exc}")
        return
    print(f"{label}: OK {result}")


def v1_style():
    from pydantic import validator

    class User(BaseModel):
        name: str
        age: int

        @validator("name")
        def normalise_name(cls, value):
            return value.strip().title()

        class Config:
            orm_mode = True

    user = User.from_orm(Row("  ada lovelace ", 36))
    return user.dict() if hasattr(user, "dict") and not hasattr(user, "model_dump") else user.model_dump()


def v2_style():
    from pydantic import ConfigDict, field_validator

    class User(BaseModel):
        model_config = ConfigDict(from_attributes=True)

        name: str
        age: int

        @field_validator("name")
        @classmethod
        def normalise_name(cls, value):
            return value.strip().title()

    user = User.model_validate(Row("  ada lovelace ", 36))
    return user.model_dump()


def main() -> None:
    print("pydantic version:", pydantic.VERSION)
    try_call("v1 style (@validator + Config.orm_mode + from_orm)", v1_style)
    try_call("v2 style (@field_validator + ConfigDict(from_attributes=True) + model_validate)", v2_style)


if __name__ == "__main__":
    main()

"""Demo: the same validation code, three pydantic eras, different error messages.

pydantic v1 (2021 era) and v2 (2024 and 2026 eras) all reject
``age="not-a-number"``, but they explain the rejection in different
words and formats — and the v2 error link moves from 2.11 to 2.14.
Run it with:

    python -m deptime run --snippet examples/demo.py --eras examples/eras.json
"""

from pydantic import BaseModel, ValidationError
import pydantic


class User(BaseModel):
    name: str
    age: int


def main() -> None:
    print("pydantic version:", pydantic.VERSION)
    try:
        User(name="Ada", age="not-a-number")
    except ValidationError as e:
        print(e)


if __name__ == "__main__":
    main()

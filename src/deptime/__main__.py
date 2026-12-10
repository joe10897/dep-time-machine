"""Allow ``python -m deptime ...``."""

from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())

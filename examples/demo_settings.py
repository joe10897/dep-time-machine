"""Demo 3: BaseSettings moved out of pydantic in v2.

pydantic v1 (2021) ships ``BaseSettings`` inside pydantic itself:
``from pydantic import BaseSettings``.

pydantic v2 (2024 and 2026) removed it: the same import raises
``PydanticImportError``, and settings live in the separate
``pydantic-settings`` package: ``from pydantic_settings import
BaseSettings``.

This snippet tries both import paths and, for whichever one works,
loads two values from the environment, so the diff shows exactly
where the move happened — and that the env-var behaviour itself
survived the move.

Run it with:

    python -m deptime run --snippet examples/demo_settings.py --eras examples/eras_settings.json
"""

import os

import pydantic

os.environ["APP_APP_NAME"] = "from-env"  # env_prefix="APP_" + field "app_name"
os.environ["APP_DEBUG"] = "true"


def try_call(label, fn):
    try:
        result = fn()
    except Exception as exc:  # noqa: BLE001 - the point is to show the failure
        print(f"{label}: ERROR {type(exc).__name__}: {exc}")
        return None
    print(f"{label}: OK {result}")
    return result


def main() -> None:
    print("pydantic version:", pydantic.VERSION)
    try:
        import pydantic_settings

        print("pydantic-settings version:", pydantic_settings.__version__)
    except Exception as exc:  # noqa: BLE001
        print(f"pydantic-settings version: ERROR {type(exc).__name__}: {exc}")

    def from_pydantic():
        from pydantic import BaseSettings

        class AppSettings(BaseSettings):
            app_name: str = "default"
            debug: bool = False

            class Config:
                env_prefix = "APP_"

        return AppSettings().model_dump() if hasattr(AppSettings(), "model_dump") else AppSettings().dict()

    def from_pydantic_settings():
        from pydantic_settings import BaseSettings, SettingsConfigDict

        class AppSettings(BaseSettings):
            model_config = SettingsConfigDict(env_prefix="APP_")
            app_name: str = "default"
            debug: bool = False

        return AppSettings().model_dump()

    try_call("pydantic.BaseSettings", from_pydantic)
    try_call("pydantic_settings.BaseSettings", from_pydantic_settings)


if __name__ == "__main__":
    main()

"""Probe: openai behaviour across eras (offline, deterministic).

No network: client construction with a fake key, model objects, error
types, pydantic integration. The 2021 era (0.11.x) predates the client
rewrite, so several probes record absence as a labelled line.
"""
import os

# Clear host env: API settings and proxies (httpx reads proxy env at client
# construction; a host proxy URL must not leak into the measurement).
for _var in ("OPENAI_API_KEY", "OPENAI_BASE_URL", "OPENAI_API_BASE", "OPENAI_ORG_ID",
             "OPENAI_ORGANIZATION", "OPENAI_PROJECT", "HTTP_PROXY", "HTTPS_PROXY",
             "ALL_PROXY", "http_proxy", "https_proxy", "all_proxy", "NO_PROXY", "no_proxy"):
    os.environ.pop(_var, None)
import openai

# 1. public surface: client class vs module-level API objects
print("has OpenAI client:", hasattr(openai, "OpenAI"))
print("has ChatCompletion:", hasattr(openai, "ChatCompletion"))
print("has Completion:", hasattr(openai, "Completion"))
print("error names:", sorted(n for n in dir(openai) if n.endswith("Error")))

# 2. client construction with a fake key + defaults
try:
    client = openai.OpenAI(api_key="sk-test-fake")
    print("client base_url:", str(client.base_url))
    print("client max_retries:", client.max_retries)
    print("client timeout:", client.timeout)
except Exception as exc:
    print("client construction raises:", type(exc).__name__, str(exc)[:120])
    openai.api_key = "sk-test-fake"
    print("module api_base:", getattr(openai, "api_base", "missing"))

# 3. missing API key error path
try:
    openai.OpenAI()
    print("missing key: no error")
except Exception as exc:
    print("missing key raises:", type(exc).__name__, str(exc).splitlines()[0][:160])

# 4. chat completion model object (pydantic-backed in 1.x+)
try:
    from openai.types.chat import ChatCompletion, ChatCompletionMessage
    from openai.types.chat.chat_completion import Choice

    completion = ChatCompletion(
        id="chatcmpl-probe",
        created=1700000000,
        model="gpt-probe",
        object="chat.completion",
        choices=[
            Choice(
                finish_reason="stop",
                index=0,
                message=ChatCompletionMessage(role="assistant", content="hi"),
            )
        ],
    )
    print("completion dump keys:", sorted(completion.model_dump().keys()))
    print("completion choice content:", completion.choices[0].message.content)
    print("completion extra field kept:", "system_fingerprint" in completion.model_dump())
except Exception as exc:
    print("completion model raises:", type(exc).__name__, str(exc)[:120])

# 5. invalid model object validation error
try:
    from openai.types.chat import ChatCompletion

    ChatCompletion(id="x")
    print("invalid completion: no error")
except Exception as exc:
    first = str(exc).splitlines()[0] if str(exc) else ""
    print("invalid completion raises:", type(exc).__name__, first[:160])

# 6. pydantic integration helper
try:
    from pydantic import BaseModel

    class Weather(BaseModel):
        city: str
        unit: str = "celsius"

    tool = openai.pydantic_function_tool(Weather, name="get_weather")
    print("pydantic tool type:", tool.get("type"))
    print("pydantic tool params:", sorted(tool["function"]["parameters"]["properties"].keys()))
    print("pydantic tool required:", tool["function"]["parameters"].get("required"))
except Exception as exc:
    print("pydantic tool raises:", type(exc).__name__, str(exc)[:120])

# 7. sentinel / constants
print("NOT_GIVEN repr:", repr(getattr(openai, "NOT_GIVEN", "missing")))

# 8. old-style error module
try:
    from openai import error as old_error

    print("old error module:", sorted(n for n in dir(old_error) if n.endswith("Error")))
except Exception as exc:
    print("old error module raises:", type(exc).__name__, str(exc)[:120])

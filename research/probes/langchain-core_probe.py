"""Probe: langchain-core behaviour across eras (offline, deterministic).

Prompt templates, output parsers, messages, runnables. No network, no LLM.
"""
# 1. prompt template formatting
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate

template = PromptTemplate.from_template("Hello {name}, you are {age}.")
print("template vars:", sorted(template.input_variables))
print("template format:", repr(template.format(name="Ada", age=36)))

# 2. missing variable error path
try:
    template.format(name="Ada")
    print("missing var: no error")
except Exception as exc:
    print("missing var raises:", type(exc).__name__, str(exc).splitlines()[0][:160])

# 3. chat prompt template
chat = ChatPromptTemplate.from_messages(
    [("system", "You are {role}."), ("human", "{question}")]
)
messages = chat.format_messages(role="helpful", question="2+2?")
print("chat messages:", [(m.type, m.content) for m in messages])

# 4. message objects + dict round trip
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, message_to_dict

msgs = [SystemMessage(content="sys"), HumanMessage(content="hi"), AIMessage(content="yo")]
print("message types:", [m.type for m in msgs])
print("message dict keys:", sorted(message_to_dict(msgs[1]).keys()))
print("message dict data keys:", sorted(message_to_dict(msgs[1])["data"].keys()))

# 5. string output parser
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser

print("str parser:", repr(StrOutputParser().invoke(AIMessage(content="answer"))))
print("str parser plain:", repr(StrOutputParser().invoke("plain")))

# 6. JSON output parser: valid, fenced, invalid
parser = JsonOutputParser()
print("json parser:", parser.parse('{"a": 1, "b": [2, 3]}'))
print("json parser fenced:", parser.parse('```json\n{"a": 1}\n```'))
try:
    parser.parse("not json at all")
    print("json invalid: no error")
except Exception as exc:
    print("json invalid raises:", type(exc).__name__, str(exc).splitlines()[0][:160])

# 7. runnable composition
from langchain_core.runnables import RunnableLambda

chain = RunnableLambda(lambda x: x + 1) | RunnableLambda(lambda x: x * 10)
print("chain invoke:", chain.invoke(4))
print("chain batch:", chain.batch([1, 2, 3]))

# 8. pydantic output parser format instructions
try:
    from langchain_core.output_parsers import PydanticOutputParser
    from pydantic import BaseModel, Field

    class Joke(BaseModel):
        setup: str = Field(description="the setup")
        punchline: str = Field(description="the punchline")

    instructions = PydanticOutputParser(pydantic_object=Joke).get_format_instructions()
    print("pydantic instructions first line:", instructions.splitlines()[0][:120])
    print("pydantic instructions mentions setup:", "setup" in instructions)
except Exception as exc:
    print("pydantic parser raises:", type(exc).__name__, str(exc)[:120])

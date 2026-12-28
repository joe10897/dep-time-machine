from langchain_core.exceptions import OutputParserException
from langchain_core.output_parsers import JsonOutputParser
def parse_llm_output(text):
    try:
        result = JsonOutputParser().parse(text)
    except OutputParserException:
        return {"raw": text}
    if isinstance(result, dict):
        return result
    return {"raw": text}

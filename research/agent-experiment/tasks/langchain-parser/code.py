from langchain_core.output_parsers import JsonOutputParser

def parse_llm_output(text):
    result = JsonOutputParser().parse(text)
    if isinstance(result, dict):
        return result
    return {"raw": result}

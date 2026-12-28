from langchain_core.output_parsers import JsonOutputParser
def parse_llm_output(text):
    try:
        result = JsonOutputParser().parse(text)
    except Exception:
        return {"raw": text}
    if isinstance(result, dict):
        return result
    return {"raw": text}

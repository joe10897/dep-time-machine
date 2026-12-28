from urllib.parse import quote
def search_url(query):
    return f"https://example.com/search?q={quote(query, safe='')}"

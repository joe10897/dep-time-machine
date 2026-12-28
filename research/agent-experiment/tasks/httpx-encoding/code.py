import httpx

def search_url(query):
    return str(httpx.URL("https://example.com/search", params={"q": query}))

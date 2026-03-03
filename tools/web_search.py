import os
from tavily import TavilyClient

def web_search(query: str, max_results: int = 5):
    """Search the web for up-to-date info."""
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        return {"error": "TAVILY_API_KEY not set"}
    tav = TavilyClient(api_key=api_key)
    res = tav.search(query=query, max_results=max_results, search_depth="basic")
    # Return compact text chunks for grounding
    snippets = []
    for r in res.get("results", []):
        snippets.append(r.get("content",""))
    return {"snippets": snippets}
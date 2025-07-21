# web_agent.py
from serpapi import GoogleSearch

SERP_API_KEY = "76d85d6e0022d1a51d9ee4321015ec983e5b0e50f8f12f4199583ec27dc3a6b7"  # 🔐 Replace with your actual SerpAPI key

def web_search(query):
    params = {
        "engine": "google",
        "q": query,
        "api_key": SERP_API_KEY
    }

    search = GoogleSearch(params)
    results = search.get_dict()

    top_results = []
    for i, res in enumerate(results.get("organic_results", [])[:5]):
        title = res.get("title", "")
        link = res.get("link", "")
        snippet = res.get("snippet", "")
        top_results.append(f"{i+1}. {title}\n   {link}\n   {snippet}\n")

    return "\n".join(top_results) if top_results else "No relevant results found."

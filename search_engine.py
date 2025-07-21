# search_engine.py
from serpapi import GoogleSearch

SERP_API_KEY = "76d85d6e0022d1a51d9ee4321015ec983e5b0e50f8f12f4199583ec27dc3a6b7"  # Replace with your key

def search_web(query):
    params = {
        "engine": "google",
        "q": query,
        "api_key": SERP_API_KEY
    }
    search = GoogleSearch(params)
    results = search.get_dict()
    
    search_summary = []
    for i, result in enumerate(results.get("organic_results", [])[:5]):
        entry = f"{i+1}. {result.get('title')}\n   {result.get('link')}\n"
        search_summary.append(entry)
    
    return "\n".join(search_summary)

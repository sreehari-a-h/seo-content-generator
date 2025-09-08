import httpx
from typing import List, Dict
from ..core.config import get_settings


settings = get_settings()


async def fetch_topics(seed_keyword: str, max_results: int = 10) -> List[Dict]:
    if not settings.ubersuggest_api_key:
        # Fallback mock suggestions when key missing
        base = seed_keyword.strip()
        return [{"title": f"{base} guide", "score": 70}, {"title": f"best {base}", "score": 65}, {"title": f"{base} pros and cons", "score": 60}][:max_results]

    url = f"https://{settings.ubersuggest_api_host}/keyword_suggestions"
    headers = {
        "x-rapidapi-key": settings.ubersuggest_api_key,
        "x-rapidapi-host": settings.ubersuggest_api_host,
    }
    params = {"query": seed_keyword, "language": "en", "country": "us"}

    async with httpx.AsyncClient(timeout=20) as client:
        resp = await client.get(url, headers=headers, params=params)
        resp.raise_for_status()
        data = resp.json()

    suggestions = []
    for item in data.get("data", [])[:max_results]:
        title = item.get("keyword") or item.get("text") or seed_keyword
        suggestions.append({"title": title, "score": item.get("search_volume", 0)})
    return suggestions



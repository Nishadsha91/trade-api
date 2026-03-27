from fastapi import HTTPException
from duckduckgo_search import DDGS


class NewsService:
    async def fetch_news(self, sector):
        query = f"India {sector} sector news"
        headlines = []

        try:
            with DDGS(timeout=10) as ddgs:
                results = ddgs.news(query, max_results=5)
                for item in results:
                    title = item.get("title")
                    if title:
                        headlines.append(title)
        except Exception:
            raise HTTPException(
                status_code=502,
                detail="Failed to fetch market headlines from DuckDuckGo.",
            )

        if not headlines:
            raise HTTPException(
                status_code=502,
                detail="No market headlines found for the selected sector.",
            )

        return headlines
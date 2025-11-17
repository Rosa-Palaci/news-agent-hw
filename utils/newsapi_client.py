"""Client wrapper for NewsAPI."""
import os
from typing import Any, Dict, List

import requests


class NewsApiClient:
    """Fetches headlines from NewsAPI."""

    BASE_URL = "https://newsapi.org/v2/everything"

    def __init__(self) -> None:
        self.api_key = os.getenv("NEWS_API_KEY")
        if not self.api_key:
            raise ValueError("NEWS_API_KEY must be configured")

    def search(self, query: str, page_size: int = 5) -> List[Dict[str, Any]]:
        params = {
            "q": query,
            "language": "en",
            "sortBy": "publishedAt",
            "pageSize": page_size,
            "apiKey": self.api_key,
        }
        response = requests.get(self.BASE_URL, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()
        articles = data.get("articles", [])
        normalized = []
        for article in articles:
            normalized.append(
                {
                    "title": article.get("title", ""),
                    "url": article.get("url"),
                    "snippet": article.get("description", ""),
                    "source": article.get("source", {}).get("name", "newsapi"),
                }
            )
        return normalized

"""Client wrapper for Tavily search API."""
import os
from typing import Any, Dict, List

import requests


class TavilyClient:
    """Lightweight Tavily API client."""

    BASE_URL = "https://api.tavily.com/search"

    def __init__(self) -> None:
        self.api_key = os.getenv("TAVILY_API_KEY")
        if not self.api_key:
            raise ValueError("TAVILY_API_KEY must be configured")

    def search(self, query: str, max_results: int = 5) -> List[Dict[str, Any]]:
        """Perform a search and return normalized results."""
        payload = {"api_key": self.api_key, "query": query, "max_results": max_results}
        response = requests.post(self.BASE_URL, json=payload, timeout=15)
        response.raise_for_status()
        data = response.json()
        results = data.get("results", [])
        normalized = []
        for item in results:
            normalized.append(
                {
                    "title": item.get("title", ""),
                    "url": item.get("url"),
                    "snippet": item.get("content", ""),
                    "source": "tavily",
                }
            )
        return normalized

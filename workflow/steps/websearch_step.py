"""Aggregates results from Tavily and NewsAPI."""
from typing import Any, Dict, List

from utils.newsapi_client import NewsApiClient
from utils.tavily_client import TavilyClient


class WebSearchStep:
    """Queries the configured news providers."""

    def __init__(self, tavily_client: TavilyClient, newsapi_client: NewsApiClient) -> None:
        self.tavily_client = tavily_client
        self.newsapi_client = newsapi_client

    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        question = inputs["question"]
        tavily_results: List[Dict[str, Any]] = []
        newsapi_results: List[Dict[str, Any]] = []

        try:
            tavily_results = self.tavily_client.search(question)
        except Exception as exc:
            inputs.setdefault("warnings", []).append(f"Tavily search failed: {exc}")

        try:
            newsapi_results = self.newsapi_client.search(question)
        except Exception as exc:
            inputs.setdefault("warnings", []).append(f"NewsAPI search failed: {exc}")

        if not tavily_results and not newsapi_results:
            raise RuntimeError("No results from search providers")

        combined = tavily_results + newsapi_results
        inputs["search_results"] = combined
        return inputs

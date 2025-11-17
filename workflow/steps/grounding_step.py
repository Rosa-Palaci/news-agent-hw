"""Grounding step that consolidates and deduplicates facts."""
from typing import Any, Dict, List


class GroundingStep:
    """Produces a concise summary and fact list."""

    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        results: List[Dict[str, Any]] = inputs.get("search_results", [])
        seen_titles = set()
        consolidated_lines = []
        facts = []

        for result in results:
            title = (result.get("title") or "").strip()
            snippet = (result.get("snippet") or "").strip()
            key = title.lower()
            if key in seen_titles:
                continue
            seen_titles.add(key)
            source = result.get("source", "unknown")
            line = f"[{source}] {title}: {snippet}".strip()
            consolidated_lines.append(line)
            facts.append({"title": title, "source": source, "url": result.get("url")})

        summary = "\n".join(consolidated_lines[:10])
        inputs["grounded_facts"] = facts
        inputs["summary"] = summary or "No summary available"
        return inputs

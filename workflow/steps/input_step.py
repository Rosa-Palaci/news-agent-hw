"""Input validation step for the workflow."""
import re
from typing import Any, Dict


class InputStep:
    """Validates user question and email."""

    NEWS_KEYWORDS = ["news", "happened", "pasó", "latest", "breaking"]

    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        question = (inputs.get("question") or "").strip()
        email = (inputs.get("email") or "").strip()

        if not question:
            raise ValueError("question is required")
        if not email or not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            raise ValueError("a valid email is required")

        if not any(keyword.lower() in question.lower() for keyword in self.NEWS_KEYWORDS):
            raise ValueError("question must be related to news or recent events")

        return {"question": question, "email": email}

"""Final step shaping the API response."""
from typing import Any, Dict


class OutputStep:
    """Return structure for the FastAPI endpoint."""

    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "status": "ok",
            "message": "News sent to email successfully",
            "summary": inputs.get("summary", ""),
            "warnings": inputs.get("warnings", []),
        }

"""Workflow coordinator orchestrating the news flow."""
from typing import Any, Dict, List


class WorkflowCoordinator:
    """Executes a sequence of steps for the workflow."""

    def __init__(self, steps: List[Any]):
        self.steps = steps

    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        data: Dict[str, Any] = payload
        for step in self.steps:
            data = step.run(data)
        return data

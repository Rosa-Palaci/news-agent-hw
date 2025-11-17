"""News agent responsible for orchestrating the workflow steps."""
from typing import Any, Dict

from workflow.coordinator import WorkflowCoordinator


class NewsAgent:
    """High-level agent abstraction."""

    def __init__(self, coordinator: WorkflowCoordinator) -> None:
        self.coordinator = coordinator

    def handle_question(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Delegates the work to the workflow coordinator."""
        return self.coordinator.run(payload)

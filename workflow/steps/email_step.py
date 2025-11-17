"""Step responsible for emailing the workflow output."""
from typing import Any, Dict

from utils.email_sender import EmailSender


class EmailStep:
    """Sends the grounded summary via email."""

    def __init__(self, email_sender: EmailSender) -> None:
        self.email_sender = email_sender

    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        recipient = inputs["email"]
        summary = inputs.get("summary", "No summary available")
        subject = "Your requested news digest"
        body_lines = [
            "Hello,",
            "\nHere is the summary of the news you requested:",
            summary,
        ]
        body = "\n".join(body_lines)

        self.email_sender.send_email([recipient], subject, body)
        inputs["email_status"] = "sent"
        return inputs

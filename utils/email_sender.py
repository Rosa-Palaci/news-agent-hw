"""Utility for sending emails using SMTP credentials defined in environment variables."""
import os
import smtplib
from email.mime.text import MIMEText
from typing import List


class EmailSender:
    """Simple SMTP email sender."""

    def __init__(self) -> None:
        self.sender_email = os.getenv("EMAIL_SENDER")
        self.password = os.getenv("EMAIL_PASSWORD")
        self.smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", "587"))

        if not self.sender_email or not self.password:
            raise ValueError("EMAIL_SENDER and EMAIL_PASSWORD must be configured")

    def send_email(self, recipients: List[str], subject: str, body: str) -> None:
        """Send an email to the given recipients.

        Args:
            recipients: List of destination email addresses.
            subject: Email subject.
            body: Email body text.
        """
        if not recipients:
            raise ValueError("At least one recipient is required")

        message = MIMEText(body, "plain", "utf-8")
        message["Subject"] = subject
        message["From"] = self.sender_email
        message["To"] = ", ".join(recipients)

        with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
            server.starttls()
            server.login(self.sender_email, self.password)
            server.sendmail(self.sender_email, recipients, message.as_string())

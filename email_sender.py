"""
Email Sender Module

Handles sending emails via Gmail SMTP server using app passwords.
Supports composing and sending emails with subject and message body.
"""

import smtplib
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Optional
from config import (
    GMAIL_ADDRESS,
    GMAIL_APP_PASSWORD,
    GMAIL_SMTP_SERVER,
    GMAIL_SMTP_PORT,
    DEBUG_MODE,
    ENABLE_LOGGING,
    ENABLE_EMAIL
)

# Configure logging
if ENABLE_LOGGING:
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
logger = logging.getLogger(__name__)


class EmailSender:
    """Handles email composition and sending via Gmail SMTP."""

    def __init__(self):
        """Initialize the email sender."""
        self.sender_email = GMAIL_ADDRESS
        self.app_password = GMAIL_APP_PASSWORD
        self.smtp_server = GMAIL_SMTP_SERVER
        self.smtp_port = GMAIL_SMTP_PORT

        if DEBUG_MODE:
            logger.info(f"Email Sender initialized for {self.sender_email}")

    def send_email(
        self,
        recipient: str,
        subject: str,
        message: str
    ) -> bool:
        """
        Send an email via Gmail SMTP.

        Args:
            recipient (str): Recipient email address
            subject (str): Email subject line
            message (str): Email body content

        Returns:
            bool: True if email sent successfully, False otherwise
        """
        if not ENABLE_EMAIL:
            logger.warning("Email feature is disabled")
            return False

        # Validate credentials
        if not self._validate_credentials():
            logger.error("Invalid email credentials in config")
            return False

        try:
            # Create message
            msg = MIMEMultipart()
            msg['From'] = self.sender_email
            msg['To'] = recipient
            msg['Subject'] = subject

            # Attach message body
            msg.attach(MIMEText(message, 'plain'))

            # Connect to SMTP server
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()  # Upgrade to secure connection

                # Login
                server.login(self.sender_email, self.app_password)

                # Send email
                server.send_message(msg)

            logger.info(f"Email sent successfully to {recipient}")
            return True

        except smtplib.SMTPAuthenticationError:
            logger.error("SMTP authentication failed - check Gmail app password")
            return False

        except smtplib.SMTPException as e:
            logger.error(f"SMTP error sending email: {e}")
            return False

        except Exception as e:
            logger.error(f"Unexpected error sending email: {e}")
            return False

    def _validate_credentials(self) -> bool:
        """
        Validate that email credentials are configured.

        Returns:
            bool: True if credentials are valid, False otherwise
        """
        if not self.sender_email or 'your_email' in self.sender_email:
            return False

        if not self.app_password or 'your_app_password' in self.app_password:
            return False

        return True

    def test_connection(self) -> bool:
        """
        Test SMTP connection and authentication.

        Returns:
            bool: True if connection successful, False otherwise
        """
        if not self._validate_credentials():
            logger.error("Cannot test connection - credentials not configured")
            return False

        try:
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.app_password)

            logger.info("SMTP connection test successful")
            return True

        except Exception as e:
            logger.error(f"SMTP connection test failed: {e}")
            return False


def create_email_sender() -> EmailSender:
    """
    Factory function to create an email sender instance.

    Returns:
        EmailSender: Configured email sender instance
    """
    return EmailSender()

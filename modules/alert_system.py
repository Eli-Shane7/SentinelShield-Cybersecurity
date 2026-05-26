import smtplib
from email.mime.text import MIMEText
from dotenv import load_dotenv
import os

load_dotenv()


class AlertSystem:

    def __init__(self):

        self.email_user = os.getenv(
            "EMAIL_USER"
        )

        self.email_password = os.getenv(
            "EMAIL_PASSWORD"
        )

        self.alert_email = os.getenv(
            "ALERT_EMAIL"
        )

    def send_email_alert(
        self,
        attack_type,
        source_ip,
        severity
    ):

        try:

            subject = (
                f"[SentinelShield] "
                f"{attack_type} Detected"
            )

            body = f"""
Attack Type: {attack_type}

Attacker IP:
{source_ip}

Severity:
{severity}

SentinelShield Alert System
"""

            msg = MIMEText(body)

            msg["Subject"] = subject
            msg["From"] = self.email_user
            msg["To"] = self.alert_email

            server = smtplib.SMTP(
                "smtp.gmail.com",
                587
            )

            server.starttls()

            server.login(
                self.email_user,
                self.email_password
            )

            server.send_message(msg)

            server.quit()

            print(
                "[EMAIL ALERT SENT]"
            )

        except Exception as e:

            print(
                f"[EMAIL ERROR] {e}"
            )
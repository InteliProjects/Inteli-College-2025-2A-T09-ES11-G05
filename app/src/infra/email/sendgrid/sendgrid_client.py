import sendgrid
from sendgrid.helpers.mail import Mail, Email, To, Content
from utils import logger


class SendGridClient:
    def __init__(self, api_key: str, from_email: str):
        self.sg = sendgrid.SendGridAPIClient(api_key=api_key)
        self.from_email = from_email

    def send_email(
        self,
        to_email: str,
        subject: str,
        content: str | None = None,
        html: str | None = None,
    ):
        logger.info(
            "Sending email",
            {
                "from": self.from_email,
                "to": to_email,
                "subject": subject,
                "content": content,
                "html": html,
            },
        )
        from_email_obj = Email(self.from_email)
        to_email_obj = To(to_email)
        content_obj = Content("text/plain", content)
        mail = Mail(
            from_email_obj,
            to_email_obj,
            subject,
            content_obj if content else None,
            html_content=html if html else None,
        )
        try:
            response = self.sg.send(mail)
            return response.status_code, response.body, response.headers
        except Exception as e:
            raise Exception(f"Error sending email: {e}")

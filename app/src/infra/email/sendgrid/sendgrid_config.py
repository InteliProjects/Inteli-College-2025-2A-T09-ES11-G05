import os


class SendGridConfig:
    api_key: str = os.getenv("SENDGRID_API_KEY", "")
    from_email: str = os.getenv("FROM_EMAIL", "")
    warning_email: str = os.getenv("WARNING_EMAIL", "")

    @classmethod
    def validate(cls):
        if not all([cls.api_key, cls.from_email, cls.warning_email]):
            raise ValueError("Missing or empty SendGrid configuration in .env")


SendGridConfig.validate()

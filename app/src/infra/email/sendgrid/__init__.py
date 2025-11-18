from .sendgrid_client import SendGridClient
from .sendgrid_config import SendGridConfig

sendgrid = SendGridClient(
    api_key=SendGridConfig.api_key, from_email=SendGridConfig.from_email
)

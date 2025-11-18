import sys
import os
import importlib.util
import pytest
from unittest.mock import MagicMock, patch

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

fake_utils = MagicMock()
fake_logger = MagicMock()
fake_logger.info = MagicMock()
fake_logger.error = MagicMock()
fake_logger.warning = MagicMock()
fake_logger.debug = MagicMock()

fake_utils.logger = fake_logger
sys.modules['utils'] = fake_utils
sys.modules['utils.logger'] = fake_logger

fake_sendgrid = MagicMock()
fake_sendgrid.SendGridAPIClient = MagicMock()
sys.modules['sendgrid'] = fake_sendgrid

fake_helpers = MagicMock()
fake_helpers_mail = MagicMock()
fake_helpers_mail.Mail = MagicMock()
fake_helpers_mail.Email = MagicMock()
fake_helpers_mail.To = MagicMock()
fake_helpers_mail.Content = MagicMock()
sys.modules['sendgrid.helpers'] = fake_helpers
sys.modules['sendgrid.helpers.mail'] = fake_helpers_mail

spec = importlib.util.spec_from_file_location(
    "sendgrid_client", 
    os.path.join(os.path.dirname(__file__), '..', '..', 'src', 'infra', 'email', 'sendgrid', 'sendgrid_client.py')
)
sendgrid_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sendgrid_module)

SendGridClient = sendgrid_module.SendGridClient


class TestSendGridClientInitialization:
    def setup_method(self):
        fake_sendgrid.SendGridAPIClient.reset_mock()
        fake_helpers_mail.Mail.reset_mock()
        fake_helpers_mail.Email.reset_mock()
        fake_helpers_mail.To.reset_mock()
        fake_helpers_mail.Content.reset_mock()

    def test_client_initialization(self):
        client = SendGridClient(api_key="test_api_key", from_email="test@example.com")
        
        fake_sendgrid.SendGridAPIClient.assert_called_once_with(api_key="test_api_key")
        assert client.from_email == "test@example.com"
        assert client.sg is not None

    def test_client_initialization_with_different_params(self):
        client = SendGridClient(api_key="another_key", from_email="admin@company.com")
        
        fake_sendgrid.SendGridAPIClient.assert_called_with(api_key="another_key")
        assert client.from_email == "admin@company.com"

    def test_client_initialization_with_special_characters_in_email(self):
        client = SendGridClient(api_key="key123", from_email="user+tag@domain.co.uk")
        
        fake_sendgrid.SendGridAPIClient.assert_called_with(api_key="key123")
        assert client.from_email == "user+tag@domain.co.uk"


class TestSendGridClientSendEmail:
    def setup_method(self):
        fake_sendgrid.SendGridAPIClient.reset_mock()
        fake_helpers_mail.Mail.reset_mock()
        fake_helpers_mail.Email.reset_mock()
        fake_helpers_mail.To.reset_mock()
        fake_helpers_mail.Content.reset_mock()
        
        self.client = SendGridClient(api_key="test_key", from_email="sender@example.com")
        self.mock_sg_client = MagicMock()
        self.client.sg = self.mock_sg_client

    def test_send_email_with_text_content_success(self):
        mock_response = MagicMock()
        mock_response.status_code = 202
        mock_response.body = b'{"message": "success"}'
        mock_response.headers = {"Content-Type": "application/json"}
        self.mock_sg_client.send.return_value = mock_response
        
        mock_from_email = MagicMock()
        mock_to_email = MagicMock()
        mock_content = MagicMock()
        mock_mail = MagicMock()
        
        fake_helpers_mail.Email.return_value = mock_from_email
        fake_helpers_mail.To.return_value = mock_to_email
        fake_helpers_mail.Content.return_value = mock_content
        fake_helpers_mail.Mail.return_value = mock_mail
        
        result = self.client.send_email(
            to_email="recipient@example.com",
            subject="Test Subject",
            content="Test content"
        )
        
        assert result == (202, b'{"message": "success"}', {"Content-Type": "application/json"})
        
        fake_helpers_mail.Email.assert_called_once_with("sender@example.com")
        fake_helpers_mail.To.assert_called_once_with("recipient@example.com")
        fake_helpers_mail.Content.assert_called_once_with("text/plain", "Test content")
        fake_helpers_mail.Mail.assert_called_once_with(
            mock_from_email,
            mock_to_email,
            "Test Subject",
            mock_content,
            html_content=None
        )
        self.mock_sg_client.send.assert_called_once_with(mock_mail)

    def test_send_email_with_html_content_success(self):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.body = b'{"message": "delivered"}'
        mock_response.headers = {"Content-Type": "application/json"}
        self.mock_sg_client.send.return_value = mock_response
        
        mock_from_email = MagicMock()
        mock_to_email = MagicMock()
        mock_mail = MagicMock()
        
        fake_helpers_mail.Email.return_value = mock_from_email
        fake_helpers_mail.To.return_value = mock_to_email
        fake_helpers_mail.Mail.return_value = mock_mail
        
        result = self.client.send_email(
            to_email="user@domain.com",
            subject="HTML Email",
            html="<h1>Hello World</h1><p>This is HTML content</p>"
        )
        
        assert result == (200, b'{"message": "delivered"}', {"Content-Type": "application/json"})
        
        fake_helpers_mail.Email.assert_called_once_with("sender@example.com")
        fake_helpers_mail.To.assert_called_once_with("user@domain.com")
        fake_helpers_mail.Content.assert_called_once_with("text/plain", None)  # Content is always created
        fake_helpers_mail.Mail.assert_called_once_with(
            mock_from_email,
            mock_to_email,
            "HTML Email",
            None,
            html_content="<h1>Hello World</h1><p>This is HTML content</p>"
        )

    def test_send_email_with_both_content_and_html(self):
        mock_response = MagicMock()
        mock_response.status_code = 202
        mock_response.body = b'{"message": "success"}'
        mock_response.headers = {}
        self.mock_sg_client.send.return_value = mock_response
        
        mock_from_email = MagicMock()
        mock_to_email = MagicMock()
        mock_content = MagicMock()
        mock_mail = MagicMock()
        
        fake_helpers_mail.Email.return_value = mock_from_email
        fake_helpers_mail.To.return_value = mock_to_email
        fake_helpers_mail.Content.return_value = mock_content
        fake_helpers_mail.Mail.return_value = mock_mail
        
        result = self.client.send_email(
            to_email="recipient@test.com",
            subject="Dual Content Email",
            content="Plain text content",
            html="<p>HTML content</p>"
        )
        
        assert result == (202, b'{"message": "success"}', {})
        
        fake_helpers_mail.Content.assert_called_once_with("text/plain", "Plain text content")
        fake_helpers_mail.Mail.assert_called_once_with(
            mock_from_email,
            mock_to_email,
            "Dual Content Email",
            mock_content,
            html_content="<p>HTML content</p>"
        )

    def test_send_email_without_content_or_html(self):
        mock_response = MagicMock()
        mock_response.status_code = 202
        mock_response.body = b'{"message": "success"}'
        mock_response.headers = {}
        self.mock_sg_client.send.return_value = mock_response
        
        mock_from_email = MagicMock()
        mock_to_email = MagicMock()
        mock_mail = MagicMock()
        
        fake_helpers_mail.Email.return_value = mock_from_email
        fake_helpers_mail.To.return_value = mock_to_email
        fake_helpers_mail.Mail.return_value = mock_mail
        
        result = self.client.send_email(
            to_email="recipient@test.com",
            subject="Empty Content Email"
        )
        
        assert result == (202, b'{"message": "success"}', {})
        
        fake_helpers_mail.Content.assert_called_once_with("text/plain", None)
        fake_helpers_mail.Mail.assert_called_once_with(
            mock_from_email,
            mock_to_email,
            "Empty Content Email",
            None,
            html_content=None
        )

    def test_send_email_api_exception(self):
        self.mock_sg_client.send.side_effect = Exception("API Error: Invalid API key")
        
        with pytest.raises(Exception, match="Error sending email: API Error: Invalid API key"):
            self.client.send_email(
                to_email="recipient@example.com",
                subject="Test Subject",
                content="Test content"
            )

    def test_send_email_network_exception(self):
        self.mock_sg_client.send.side_effect = ConnectionError("Network timeout")
        
        with pytest.raises(Exception, match="Error sending email: Network timeout"):
            self.client.send_email(
                to_email="recipient@example.com",
                subject="Test Subject",
                content="Test content"
            )

    def test_send_email_authentication_exception(self):
        self.mock_sg_client.send.side_effect = Exception("401 Unauthorized")
        
        with pytest.raises(Exception, match="Error sending email: 401 Unauthorized"):
            self.client.send_email(
                to_email="recipient@example.com",
                subject="Test Subject",
                content="Test content"
            )


class TestSendGridClientIntegration:
    def setup_method(self):
        fake_sendgrid.SendGridAPIClient.reset_mock()
        fake_helpers_mail.Mail.reset_mock()
        fake_helpers_mail.Email.reset_mock()
        fake_helpers_mail.To.reset_mock()
        fake_helpers_mail.Content.reset_mock()

    def test_full_email_workflow_success(self):
        # Setup client
        client = SendGridClient(api_key="integration_key", from_email="system@company.com")
        mock_sg_client = MagicMock()
        client.sg = mock_sg_client
        
        # Setup successful response
        mock_response = MagicMock()
        mock_response.status_code = 202
        mock_response.body = b'{"message": "Email queued for delivery"}'
        mock_response.headers = {"X-Message-Id": "abc123"}
        mock_sg_client.send.return_value = mock_response
        
        # Setup mock objects
        mock_from_email = MagicMock()
        mock_to_email = MagicMock()
        mock_content = MagicMock()
        mock_mail = MagicMock()
        
        fake_helpers_mail.Email.return_value = mock_from_email
        fake_helpers_mail.To.return_value = mock_to_email
        fake_helpers_mail.Content.return_value = mock_content
        fake_helpers_mail.Mail.return_value = mock_mail
        
        # Send multiple emails
        results = []
        emails = [
            {"to_email": "user1@example.com", "subject": "Welcome", "content": "Welcome to our service!"},
            {"to_email": "user2@example.com", "subject": "Newsletter", "html": "<h1>Monthly Newsletter</h1>"},
            {"to_email": "user3@example.com", "subject": "Notification", "content": "Your order is ready"}
        ]
        
        for email in emails:
            result = client.send_email(**email)
            results.append(result)
        
        # Verify all emails were sent successfully
        assert len(results) == 3
        for result in results:
            assert result[0] == 202  # status_code
            assert "Email queued for delivery" in result[1].decode()  # body
        
        # Verify SendGrid API was called 3 times
        assert mock_sg_client.send.call_count == 3

    def test_error_handling_workflow(self):
        # Setup client
        client = SendGridClient(api_key="error_test_key", from_email="error@test.com")
        mock_sg_client = MagicMock()
        client.sg = mock_sg_client
        
        # Setup mixed responses: success, failure, success
        mock_success_response = MagicMock()
        mock_success_response.status_code = 202
        mock_success_response.body = b'{"message": "success"}'
        mock_success_response.headers = {}
        
        mock_error_response = MagicMock()
        mock_error_response.status_code = 400
        mock_error_response.body = b'{"errors": [{"message": "Invalid email address"}]}'
        mock_error_response.headers = {}
        
        mock_sg_client.send.side_effect = [
            mock_success_response,
            Exception("Invalid recipient email"),
            mock_success_response
        ]
        
        # Setup mock objects
        mock_from_email = MagicMock()
        mock_to_email = MagicMock()
        mock_content = MagicMock()
        mock_mail = MagicMock()
        
        fake_helpers_mail.Email.return_value = mock_from_email
        fake_helpers_mail.To.return_value = mock_to_email
        fake_helpers_mail.Content.return_value = mock_content
        fake_helpers_mail.Mail.return_value = mock_mail
        
        # Send first email (should succeed)
        result1 = client.send_email(
            to_email="valid@example.com",
            subject="Valid Email",
            content="This should work"
        )
        assert result1[0] == 202
        
        # Send second email (should fail)
        with pytest.raises(Exception, match="Error sending email: Invalid recipient email"):
            client.send_email(
                to_email="invalid-email",
                subject="Invalid Email",
                content="This should fail"
            )
        
        # Send third email (should succeed)
        result3 = client.send_email(
            to_email="another@example.com",
            subject="Another Valid Email",
            content="This should also work"
        )
        assert result3[0] == 202
        
        # Verify SendGrid API was called 3 times
        assert mock_sg_client.send.call_count == 3

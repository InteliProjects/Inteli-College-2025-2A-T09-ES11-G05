import sys
import os
import importlib.util
import pytest
from unittest.mock import MagicMock, patch

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

fake_utils = MagicMock()
fake_logger = MagicMock()
sys.modules['utils'] = fake_utils
sys.modules['utils.logger'] = fake_logger

fake_pika = MagicMock()
fake_pika.BlockingConnection = MagicMock()
fake_pika.ConnectionParameters = MagicMock()
fake_pika.PlainCredentials = MagicMock()
fake_pika.BasicProperties = MagicMock()
sys.modules['pika'] = fake_pika

spec = importlib.util.spec_from_file_location(
    "rabbitmq_client", 
    os.path.join(os.path.dirname(__file__), '..', '..', 'src', 'infra', 'queue', 'rabbitmq', 'rabbitmq_client.py')
)
rabbitmq_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rabbitmq_module)

RabbitMQClient = rabbitmq_module.RabbitMQClient


class TestRabbitMQClientInitialization:
    def test_client_initialization(self):
        client = RabbitMQClient(host="localhost", port=5672, username="guest", password="guest")
        
        assert client._host == "localhost"
        assert client._port == 5672
        assert client._username == "guest"
        assert client._password == "guest"
        assert client._connection is None
        assert client._channel is None

    def test_client_initialization_with_different_params(self):
        client = RabbitMQClient(host="rabbitmq.example.com", port=5673, username="admin", password="secret")
        
        assert client._host == "rabbitmq.example.com"
        assert client._port == 5673
        assert client._username == "admin"
        assert client._password == "secret"


class TestRabbitMQClientConnection:
    def setup_method(self):
        fake_pika.BlockingConnection.reset_mock()
        fake_pika.ConnectionParameters.reset_mock()
        fake_pika.PlainCredentials.reset_mock()
        
        self.mock_connection = MagicMock()
        self.mock_channel = MagicMock()
        fake_pika.BlockingConnection.return_value = self.mock_connection
        self.mock_connection.channel.return_value = self.mock_channel

    def test_connect_creates_connection(self):
        client = RabbitMQClient(host="localhost", port=5672, username="guest", password="guest")
        
        client.connect()
        
        fake_pika.PlainCredentials.assert_called_once_with(username="guest", password="guest")
        fake_pika.ConnectionParameters.assert_called_once()
        fake_pika.BlockingConnection.assert_called_once()
        assert client._connection == self.mock_connection
        assert client._channel == self.mock_channel


class TestRabbitMQClientQueueOperations:
    def setup_method(self):
        fake_pika.BlockingConnection.reset_mock()
        
        self.mock_connection = MagicMock()
        self.mock_channel = MagicMock()
        fake_pika.BlockingConnection.return_value = self.mock_connection
        self.mock_connection.channel.return_value = self.mock_channel

    def test_declare_queue_without_channel(self):
        client = RabbitMQClient(host="localhost", port=5672, username="guest", password="guest")
        
        client.declare_queue("test_queue")
        
        self.mock_channel.queue_decla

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

fake_minio = MagicMock()
fake_minio.Minio = MagicMock()
sys.modules['minio'] = fake_minio

fake_deleteobjects = MagicMock()
fake_deleteobjects.DeleteObject = MagicMock()
sys.modules['minio.deleteobjects'] = fake_deleteobjects

fake_notificationconfig = MagicMock()
fake_notificationconfig.QueueConfig = MagicMock()
fake_notificationconfig.NotificationConfig = MagicMock()
sys.modules['minio.notificationconfig'] = fake_notificationconfig

spec = importlib.util.spec_from_file_location(
    "minio_client", 
    os.path.join(os.path.dirname(__file__), '..', '..', 'src', 'infra', 'dl', 'minio', 'minio_client.py')
)
minio_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(minio_module)

MinioClient = minio_module.MinioClient


class TestMinioClientInitialization:
    def setup_method(self):
        fake_minio.Minio.reset_mock()
        fake_deleteobjects.DeleteObject.reset_mock()
        fake_notificationconfig.QueueConfig.reset_mock()
        fake_notificationconfig.NotificationConfig.reset_mock()

    def test_client_initialization(self):
        client = MinioClient(
            host="localhost", 
            port=9000, 
            user="user", 
            password="pass", 
            secure=False
        )
        
        fake_minio.Minio.assert_called_once_with(
            endpoint="localhost:9000",
            access_key="user",
            secret_key="pass",
            secure=False
        )
        assert client._client is not None

    def test_client_initialization_secure(self):
        client = MinioClient(
            host="minio.example.com", 
            port=443, 
            user="admin", 
            password="secret", 
            secure=True
        )
        
        fake_minio.Minio.assert_called_with(
            endpoint="minio.example.com:443",
            access_key="admin",
            secret_key="secret",
            secure=True
        )

    def test_client_initialization_different_params(self):
        client = MinioClient(
            host="192.168.1.100", 
            port=9001, 
            user="testuser", 
            password="testpass", 
            secure=False
        )
        
        fake_minio.Minio.assert_called_with(
            endpoint="192.168.1.100:9001",
            access_key="testuser",
            secret_key="testpass",
            secure=False
        )


class TestMinioClientBucketOperations:
    def setup_method(self):
        fake_minio.Minio.reset_mock()
        fake_deleteobjects.DeleteObject.reset_mock()
        fake_notificationconfig.QueueConfig.reset_mock()
        fake_notificationconfig.NotificationConfig.reset_mock()
        
        self.client = MinioClient(
            host="localhost", 
            port=9000, 
            user="user", 
            password="pass", 
            secure=False
        )
        self.mock_minio_client = MagicMock()
        self.client._client = self.mock_minio_client

    def test_make_bucket_if_not_exists_bucket_does_not_exist(self):
        self.mock_minio_client.bucket_exists.return_value = False
        
        self.client.make_bucket_if_not_exists("test-bucket")
        
        self.mock_minio_client.bucket_exists.assert_called_once_with("test-bucket")
        self.mock_minio_client.make_bucket.assert_called_once_with("test-bucket")

    def test_make_bucket_if_not_exists_bucket_already_exists(self):
        self.mock_minio_client.bucket_exists.return_value = True
        
        self.client.make_bucket_if_not_exists("existing-bucket")
        
        self.mock_minio_client.bucket_exists.assert_called_once_with("existing-bucket")
        self.mock_minio_client.make_bucket.assert_not_called()

    def test_make_bucket_if_not_exists_multiple_buckets(self):
        self.mock_minio_client.bucket_exists.side_effect = [False, True, False]
        
        self.client.make_bucket_if_not_exists("new-bucket-1")
        self.client.make_bucket_if_not_exists("existing-bucket")
        self.client.make_bucket_if_not_exists("new-bucket-2")
        
        assert self.mock_minio_client.bucket_exists.call_count == 3
        assert self.mock_minio_client.make_bucket.call_count == 2


class TestMinioClientNotificationOperations:
    def setup_method(self):
        fake_minio.Minio.reset_mock()
        fake_deleteobjects.DeleteObject.reset_mock()
        fake_notificationconfig.QueueConfig.reset_mock()
        fake_notificationconfig.NotificationConfig.reset_mock()
        
        self.client = MinioClient(
            host="localhost", 
            port=9000, 
            user="user", 
            password="pass", 
            secure=False
        )
        self.mock_minio_client = MagicMock()
        self.client._client = self.mock_minio_client

    def test_register_bucket_notifications_success(self):
        events = ["s3:ObjectCreated:*", "s3:ObjectRemoved:*"]
        
        self.client.register_bucket_notifications("test-bucket", events)
        
        fake_notificationconfig.QueueConfig.assert_called_once_with(
            queue="arn:minio:sqs::PRIMARY:amqp",
            events=events
        )
        fake_notificationconfig.NotificationConfig.assert_called_once()
        self.mock_minio_client.set_bucket_notification.assert_called_once()


class TestMinioClientObjectOperations:
    def setup_method(self):
        fake_minio.Minio.reset_mock()
        fake_deleteobjects.DeleteObject.reset_mock()
        fake_notificationconfig.QueueConfig.reset_mock()
        fake_notificationconfig.NotificationConfig.reset_mock()
        
        self.client = MinioClient(
            host="localhost", 
            port=9000, 
            user="user", 
            password="pass", 
            secure=False
        )
        self.mock_minio_client = MagicMock()
        self.client._client = self.mock_minio_client

    def test_remove_objects_success(self):
        object_names = ["file1.txt", "file2.txt", "file3.txt"]
        self.mock_minio_client.remove_objects.return_value = []
        
        self.client.remove_objects("test-bucket", object_names)
        
        self.mock_minio_client.remove_objects.assert_called_once()
        call_args = self.mock_minio_client.remove_objects.call_args
        assert call_args[1]["bucket_name"] == "test-bucket"
        
        assert fake_deleteobjects.DeleteObject.call_count == 3
        fake_deleteobjects.DeleteObject.assert_any_call("file1.txt")
        fake_deleteobjects.DeleteObject.assert_any_call("file2.txt")
        fake_deleteobjects.DeleteObject.assert_any_call("file3.txt")

    def test_remove_objects_with_errors(self):
        object_names = ["file1.txt", "file2.txt"]
        mock_error = MagicMock()
        mock_error.__str__ = lambda x: "Delete failed"
        self.mock_minio_client.remove_objects.return_value = [mock_error]
        
        self.client.remove_objects("test-bucket", object_names)
        
        self.mock_minio_client.remove_objects.assert_called_once()


class TestMinioClientDownloadOperations:
    def setup_method(self):
        fake_minio.Minio.reset_mock()
        fake_deleteobjects.DeleteObject.reset_mock()
        fake_notificationconfig.QueueConfig.reset_mock()
        fake_notificationconfig.NotificationConfig.reset_mock()
        
        self.client = MinioClient(
            host="localhost", 
            port=9000, 
            user="user", 
            password="pass", 
            secure=False
        )
        self.mock_minio_client = MagicMock()
        self.client._client = self.mock_minio_client

    def test_download_object_success(self):
        mock_data = MagicMock()
        self.mock_minio_client.fget_object.return_value = mock_data
        
        result = self.client.download_object(
            bucket_name="test-bucket",
            object_name="test-file.txt",
            file_path="/tmp/test-file.txt"
        )
        
        assert result == mock_data
        self.mock_minio_client.fget_object.assert_called_once_with(
            bucket_name="test-bucket",
            object_name="test-file.txt",
            file_path="/tmp/test-file.txt"
        )

    def test_download_object_exception(self):
        self.mock_minio_client.fget_object.side_effect = Exception("Download failed")
        
        with pytest.raises(Exception, match="Error getting object test-file.txt from bucket test-bucket: Download failed"):
            self.client.download_object(
                bucket_name="test-bucket",
                object_name="test-file.txt",
                file_path="/tmp/test-file.txt"
            )

    def test_download_object_network_error(self):
        self.mock_minio_client.fget_object.side_effect = ConnectionError("Network error")
        
        with pytest.raises(Exception, match="Error getting object data.json from bucket data-bucket: Network error"):
            self.client.download_object(
                bucket_name="data-bucket",
                object_name="data.json",
                file_path="/tmp/data.json"
            )

    def test_download_object_file_not_found(self):
        self.mock_minio_client.fget_object.side_effect = FileNotFoundError("Object not found")
        
        with pytest.raises(Exception, match="Error getting object missing.txt from bucket test-bucket: Object not found"):
            self.client.download_object(
                bucket_name="test-bucket",
                object_name="missing.txt",
                file_path="/tmp/missing.txt"
            )


class TestMinioClientIntegration:
    def setup_method(self):
        fake_minio.Minio.reset_mock()
        fake_deleteobjects.DeleteObject.reset_mock()
        fake_notificationconfig.QueueConfig.reset_mock()
        fake_notificationconfig.NotificationConfig.reset_mock()

    def test_full_workflow(self):
        client = MinioClient(
            host="localhost", 
            port=9000, 
            user="user", 
            password="pass", 
            secure=False
        )
        mock_minio_client = MagicMock()
        client._client = mock_minio_client
        
        mock_minio_client.bucket_exists.return_value = False
        mock_minio_client.remove_objects.return_value = []
        mock_data = MagicMock()
        mock_minio_client.fget_object.return_value = mock_data
        
        client.make_bucket_if_not_exists("integration-bucket")
        
        client.register_bucket_notifications("integration-bucket", ["s3:ObjectCreated:*"])
        
        client.remove_objects("integration-bucket", ["old-file1.txt", "old-file2.txt"])
        
        result = client.download_object(
            bucket_name="integration-bucket",
            object_name="data.csv",
            file_path="/tmp/data.csv"
        )
        
        mock_minio_client.bucket_exists.assert_called_once_with("integration-bucket")
        mock_minio_client.make_bucket.assert_called_once_with("integration-bucket")
        mock_minio_client.set_bucket_notification.assert_called_once()
        mock_minio_client.remove_objects.assert_called_once()
        mock_minio_client.fget_object.assert_called_once_with(
            bucket_name="integration-bucket",
            object_name="data.csv",
            file_path="/tmp/data.csv"
        )
        assert result == mock_data

    def test_error_handling_workflow(self):
        client = MinioClient(
            host="localhost", 
            port=9000, 
            user="user", 
            password="pass", 
            secure=False
        )
        mock_minio_client = MagicMock()
        client._client = mock_minio_client
        
        mock_minio_client.bucket_exists.return_value = True  # Bucket already exists
        mock_minio_client.remove_objects.return_value = [MagicMock()]  # Has errors
        mock_minio_client.fget_object.side_effect = Exception("Download failed")
        
        client.make_bucket_if_not_exists("existing-bucket")
        
        client.remove_objects("existing-bucket", ["file1.txt"])
        
        with pytest.raises(Exception, match="Error getting object missing.txt from bucket existing-bucket: Download failed"):
            client.download_object(
                bucket_name="existing-bucket",
                object_name="missing.txt",
                file_path="/tmp/missing.txt"
            )
        
        mock_minio_client.bucket_exists.assert_called_once_with("existing-bucket")
        mock_minio_client.make_bucket.assert_not_called()
        mock_minio_client.remove_objects.assert_called_once()
        mock_minio_client.fget_object.assert_called_once()

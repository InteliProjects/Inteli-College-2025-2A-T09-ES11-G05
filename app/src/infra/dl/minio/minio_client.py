from minio import Minio
from minio.deleteobjects import DeleteObject
from minio.notificationconfig import QueueConfig, NotificationConfig

from utils import logger


class MinioClient:
    _client: Minio

    def __init__(self, host: str, port: int, user: str, password: str, secure: bool):
        self._client = Minio(
            endpoint=f"{host}:{port}",
            access_key=user,
            secret_key=password,
            secure=secure,
        )

    def make_bucket_if_not_exists(self, bucket_name: str):
        if not self._client.bucket_exists(bucket_name):
            self._client.make_bucket(bucket_name)
            logger.info("Created bucket successfully", {"bucket_name": bucket_name})
        else:
            logger.info(
                "Tried to create bucket, it already exists. No action taken.",
                {"bucket_name": bucket_name},
            )

    def register_bucket_notifications(self, bucket_name: str, events: list[str]):
        queue_config = QueueConfig(
            queue="arn:minio:sqs::PRIMARY:amqp",
            events=events,
        )
        notification_config = NotificationConfig(queue_config_list=[queue_config])
        self._client.set_bucket_notification(bucket_name, notification_config)
        logger.info(
            "Registered bucket notifications successfully",
            {"bucket_name": bucket_name, "events": events},
        )

    def remove_objects(self, bucket_name: str, object_names: list[str]):
        logger.info(
            "Removing objects",
            {"bucket_name": bucket_name, "object_names": object_names},
        )
        errors = self._client.remove_objects(
            bucket_name=bucket_name,
            delete_object_list=[
                DeleteObject(object_name) for object_name in object_names
            ],
        )
        for error in errors:
            logger.error(
                "Error occurred while deleting object",
                {"bucket_name": bucket_name, "error": str(error)},
            )
            pass

    def download_object(self, bucket_name: str, object_name: str, file_path: str):
        try:
            data = self._client.fget_object(
                bucket_name=bucket_name, object_name=object_name, file_path=file_path
            )
            logger.info(
                "Downloaded object successfully",
                {
                    "bucket_name": bucket_name,
                    "object_name": object_name,
                    "file_path": file_path,
                },
            )
            return data
        except Exception as e:
            logger.error(
                "Error occurred while downloading object",
                {
                    "bucket_name": bucket_name,
                    "object_name": object_name,
                    "file_path": file_path,
                    "error": str(e),
                },
            )
            raise Exception(
                f"Error getting object {object_name} from bucket {bucket_name}: {e}"
            )

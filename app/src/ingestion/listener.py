from utils import ThreadManager
from infra import rabbitmq
from .ingestor import Ingestor


class Listener:
    @staticmethod
    def listen():
        rabbitmq.connect()
        rabbitmq.consume(
            queue_name="file-added",
            callback=Listener.callback,
            auto_ack=True,
        )

    @staticmethod
    def callback(message):
        ThreadManager.create_thread(
            Ingestor.execute, minio_notification=message, name="ingestion"
        )

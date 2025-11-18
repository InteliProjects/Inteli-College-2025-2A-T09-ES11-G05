from dotenv import load_dotenv

load_dotenv()
from utils import ProcessManager, FilesManager, logger
from ingestion import Listener, SQL
from infra import minio, rabbitmq, ClickHouseClient


class App:
    @staticmethod
    def run():
        App.set_shutdown_hooks()
        App.prepare_rabbitmq()
        App.prepare_minio()
        App.prepare_clickhouse()
        logger.info("App is running")
        Listener.listen()

    @staticmethod
    def prepare_rabbitmq():
        rabbitmq.connect()
        rabbitmq.declare_exchange(exchange_name="minio-bucket", exchange_type="fanout")
        rabbitmq.declare_queue(
            queue_name="file-added",
            routing_key="file-added",
            exchange="minio-bucket",
        )
        rabbitmq.close()

    @staticmethod
    def prepare_minio():
        minio.make_bucket_if_not_exists("sources")
        minio.register_bucket_notifications(
            bucket_name="sources", events=["s3:ObjectCreated:*"]
        )

    @staticmethod
    def set_shutdown_hooks():
        ProcessManager.register_shutdown(rabbitmq.close)
        ProcessManager.register_shutdown(
            FilesManager.clean_directory, "./ingestion/tmp"
        )

    @staticmethod
    def prepare_clickhouse():
        clickhouse = ClickHouseClient()
        clickhouse.inject_sql(SQL.CreateRawData.get())
        clickhouse.close()


if __name__ == "__main__":
    App.run()

import os
import dotenv

dotenv.load_dotenv()


class ClickHouseConfig:
    host = os.getenv("CLICKHOUSE_HOST", "")
    port = int(os.getenv("CLICKHOUSE_PORT", ""))
    database = os.getenv("CLICKHOUSE_DATABASE", "")
    username = os.getenv("CLICKHOUSE_USERNAME", "")
    password = os.getenv("CLICKHOUSE_PASSWORD", "")

    @classmethod
    def validate(cls):
        if not all([cls.host, cls.port, cls.database, cls.username, cls.password]):
            raise ValueError("Missing or empty ClickHouse configuration in .env")

import os
from dotenv import load_dotenv

load_dotenv()


class MinioConfig:
    host: str = os.getenv("MINIO_HOST", "")
    port: int = int(os.getenv("MINIO_PORT", -1)) if os.getenv("MINIO_PORT") else -1
    user: str = os.getenv("MINIO_ROOT_USER", "")
    password: str = os.getenv("MINIO_ROOT_PASSWORD", "")
    secure: bool = os.getenv("MINIO_SECURE", "TRUE").lower() == "true"

    @classmethod
    def validate(cls):
        if not all([cls.host, cls.port > 0, cls.user, cls.password]):
            raise ValueError("Missing or empty MinIO configuration in .env")

    @classmethod
    def is_configured(cls):
        return all([cls.host, cls.port > 0, cls.user, cls.password])
from .minio_config import MinioConfig
from .minio_client import MinioClient

minio = MinioClient(
    host=MinioConfig.host,
    port=MinioConfig.port,
    user=MinioConfig.user,
    password=MinioConfig.password,
    secure=MinioConfig.secure,
)

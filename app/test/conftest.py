import pytest
from unittest.mock import MagicMock
import sys, types


def create_fake_module(name, attributes=None):
    mod = types.ModuleType(name)
    if attributes:
        for k, v in attributes.items():
            setattr(mod, k, v)
    return mod


sys.modules["utils"] = create_fake_module(
    "utils",
    {
        "ThreadManager": MagicMock(name="ThreadManager"),
        "FilesManager": MagicMock(name="FilesManager"),
        "SQLUtils": MagicMock(name="SQLUtils"),
        "logger": MagicMock(name="logger"),
    },
)

sys.modules["pipeline"] = create_fake_module(
    "pipeline", {"Pipeline": MagicMock(name="Pipeline")}
)

infra = types.ModuleType("infra")
sys.modules["infra"] = infra

infra.dl = types.ModuleType("infra.dl")
infra.queue = types.ModuleType("infra.queue")
infra.dw = types.ModuleType("infra.dw")
infra.email = types.ModuleType("infra.email")

sys.modules["infra.dl"] = infra.dl
sys.modules["infra.queue"] = infra.queue
sys.modules["infra.dw"] = infra.dw
sys.modules["infra.email"] = infra.email


infra.dl.minio = create_fake_module(
    "infra.dl.minio",
    {
        "MinioClient": MagicMock(name="MinioClient"),
        "MinioConfig": MagicMock(name="MinioConfig", validate=lambda: True),
    },
)
infra.queue.rabbitmq = create_fake_module(
    "infra.queue.rabbitmq",
    {
        "RabbitMQClient": MagicMock(name="RabbitMQClient"),
        "RabbitMQConfig": MagicMock(name="RabbitMQConfig", validate=lambda: True),
    },
)
infra.dw.clickhouse = create_fake_module(
    "infra.dw.clickhouse",
    {
        "ClickHouseClient": MagicMock(name="ClickHouseClient"),
        "ClickHouseConfig": MagicMock(name="ClickHouseConfig", validate=lambda: True),
    },
)
infra.email.sendgrid = create_fake_module(
    "infra.email.sendgrid",
    {
        "SendGridClient": MagicMock(name="SendGridClient"),
        "SendGridConfig": MagicMock(name="SendGridConfig", validate=lambda: True),
    },
)

sys.modules["infra.dl.minio"] = infra.dl.minio
sys.modules["infra.queue.rabbitmq"] = infra.queue.rabbitmq
sys.modules["infra.dw.clickhouse"] = infra.dw.clickhouse
sys.modules["infra.email.sendgrid"] = infra.email.sendgrid

infra.minio = infra.dl.minio
infra.rabbitmq = infra.queue.rabbitmq
infra.clickhouse = infra.dw.clickhouse
infra.sendgrid = infra.email.sendgrid

infra.MinioClient = infra.minio.MinioClient
infra.MinioConfig = infra.minio.MinioConfig
infra.RabbitMQClient = infra.rabbitmq.RabbitMQClient
infra.RabbitMQConfig = infra.rabbitmq.RabbitMQConfig
infra.ClickHouseClient = infra.clickhouse.ClickHouseClient
infra.ClickHouseConfig = infra.clickhouse.ClickHouseConfig
infra.SendGridClient = infra.sendgrid.SendGridClient
infra.SendGridConfig = infra.sendgrid.SendGridConfig

sys.modules["app.src.infra.dl.minio.minio_config"] = create_fake_module(
    "app.src.infra.dl.minio.minio_config", {"MinioConfig": infra.MinioConfig}
)
sys.modules["app.src.infra.queue.rabbitmq.rabbitmq_config"] = create_fake_module(
    "app.src.infra.queue.rabbitmq.rabbitmq_config",
    {"RabbitMQConfig": infra.RabbitMQConfig},
)
sys.modules["app.src.infra.dw.clickhouse.clickhouse_config"] = create_fake_module(
    "app.src.infra.dw.clickhouse.clickhouse_config",
    {"ClickHouseConfig": infra.ClickHouseConfig},
)
sys.modules["app.src.infra.email.sendgrid.sendgrid_config"] = create_fake_module(
    "app.src.infra.email.sendgrid.sendgrid_config",
    {"SendGridConfig": infra.SendGridConfig},
)

sys.modules["app.src.infra.dl.minio.minio"] = create_fake_module(
    "app.src.infra.dl.minio.minio", {"MinioClient": infra.MinioClient}
)
sys.modules["app.src.infra.queue.rabbitmq.rabbitmq_client"] = create_fake_module(
    "app.src.infra.queue.rabbitmq.rabbitmq_client",
    {"RabbitMQClient": infra.RabbitMQClient},
)
sys.modules["app.src.infra.dw.clickhouse.clickhouse_client"] = create_fake_module(
    "app.src.infra.dw.clickhouse.clickhouse_client",
    {"ClickHouseClient": infra.ClickHouseClient},
)
sys.modules["app.src.infra.email.sendgrid.sendgrid_client"] = create_fake_module(
    "app.src.infra.email.sendgrid.sendgrid_client",
    {"SendGridClient": infra.SendGridClient},
)

fake_minio_client_module = create_fake_module(
    "app.src.infra.dl.minio.minio_client",
    {"MinioClient": MagicMock(name="MinioClient")},
)
sys.modules["app.src.infra.dl.minio.minio_client"] = fake_minio_client_module


@pytest.fixture(autouse=True)
def fake_env(monkeypatch):
    monkeypatch.setenv("MINIO_ENDPOINT", "localhost")
    monkeypatch.setenv("MINIO_PORT", "9000")
    monkeypatch.setenv("MINIO_ACCESS_KEY", "fake_access")
    monkeypatch.setenv("MINIO_SECRET_KEY", "fake_secret")
    monkeypatch.setenv("MINIO_BUCKET", "fake-bucket")
    yield

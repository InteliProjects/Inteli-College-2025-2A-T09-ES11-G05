from .rabbitmq_client import RabbitMQClient
from .rabbitmq_config import RabbitMQConfig

rabbitmq = RabbitMQClient(
    host=RabbitMQConfig.host,
    port=RabbitMQConfig.port,
    username=RabbitMQConfig.username,
    password=RabbitMQConfig.password,
)

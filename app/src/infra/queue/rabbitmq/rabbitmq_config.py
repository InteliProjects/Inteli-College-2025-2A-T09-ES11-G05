import os


class RabbitMQConfig:
    host: str = os.getenv("RABBITMQ_HOST", "")
    port: int = int(os.getenv("RABBITMQ_PORT", 5672))
    username: str = os.getenv("RABBITMQ_USERNAME", "")
    password: str = os.getenv("RABBITMQ_PASSWORD", "")

    @classmethod
    def validate(cls):
        if not all([cls.host, cls.port, cls.username, cls.password]):
            raise ValueError("Missing or empty RabbitMQ configuration in .env")


RabbitMQConfig.validate()

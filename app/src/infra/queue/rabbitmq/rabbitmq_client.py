import pika
from utils import logger


class RabbitMQClient:
    def __init__(self, host: str, port: int, username: str, password: str):
        self._host = host
        self._port = port
        self._connection = None
        self._channel = None
        self._username = username
        self._password = password

    def connect(self):
        logger.info("Connecting to RabbitMQ", {"host": self._host, "port": self._port})
        if not self._connection or self._connection.is_closed:
            self._connection = pika.BlockingConnection(
                pika.ConnectionParameters(
                    host=self._host,
                    port=self._port,
                    credentials=pika.PlainCredentials(
                        username=self._username,
                        password=self._password,
                    ),
                )
            )
            self._channel = self._connection.channel()
            logger.info(
                "Connected to RabbitMQ", {"host": self._host, "port": self._port}
            )
        else:
            logger.info(
                "Already connected to RabbitMQ. No action taken.",
                {"host": self._host, "port": self._port},
            )

    def declare_queue(
        self,
        queue_name: str,
        exchange: str | None = None,
        routing_key: str | None = None,
    ):
        if self._channel:
            logger.info(
                "Declaring RabbitMQ queue",
                {
                    "queue_name": queue_name,
                    "exchange": exchange,
                    "routing_key": routing_key,
                },
            )
            self._channel.queue_declare(queue=queue_name, durable=True)
            if exchange:
                self._channel.queue_bind(
                    queue=queue_name, exchange=exchange, routing_key=routing_key
                )
                logger.info(
                    "Bound RabbitMQ queue to exchange",
                    {
                        "queue_name": queue_name,
                        "exchange": exchange,
                        "routing_key": routing_key,
                    },
                )

    def declare_exchange(self, exchange_name: str, exchange_type: str):
        if self._channel:
            self._channel.exchange_declare(
                exchange=exchange_name, exchange_type=exchange_type
            )
            logger.info(
                "Declared RabbitMQ exchange",
                {"exchange_name": exchange_name, "exchange_type": exchange_type},
            )

    def publish(self, routing_key: str, message: str, exchange: str | None = None):
        logger.info(
            "Publishing message to RabbitMQ",
            {"exchange": exchange, "routing_key": routing_key, "message": message},
        )
        try:
            if self._channel:
                self._channel.basic_publish(
                    exchange=exchange or "",
                    routing_key=routing_key,
                    body=message,
                    properties=pika.BasicProperties(delivery_mode=2),
                )
                logger.info(
                    "Message published to RabbitMQ",
                    {
                        "exchange": exchange,
                        "routing_key": routing_key,
                        "message": message,
                    },
                )
            else:
                logger.error(
                    "RabbitMQ channel is not connected",
                    {
                        "exchange": exchange,
                        "routing_key": routing_key,
                        "message": message,
                    },
                )
                raise ValueError("RabbitMQ channel is not connected")
        except Exception as e:
            logger.error("Error publishing message", {"error": str(e)})

    def consume(self, queue_name: str, auto_ack: bool, callback):
        logger.info(
            "Starting to consume messages from RabbitMQ",
            {"queue_name": queue_name, "auto_ack": auto_ack},
        )
        if self._channel:

            def wrapped_callback(ch, method, properties, body):
                logger.info(
                    "Received message from RabbitMQ", {"queue_name": queue_name}
                )
                callback(body)
                if not auto_ack:
                    ch.basic_ack(delivery_tag=method.delivery_tag)

            self._channel.basic_consume(
                queue=queue_name,
                on_message_callback=wrapped_callback,
                auto_ack=auto_ack,
            )
            self._channel.start_consuming()
        else:
            logger.error(
                "RabbitMQ channel is not connected", {"queue_name": queue_name}
            )
            raise ValueError("RabbitMQ channel is not connected")

    def close(self):
        logger.info("Closing RabbitMQ connection")
        if self._connection and self._connection.is_open:
            self._connection.close()
            self._connection = None
            self._channel = None
            logger.info("RabbitMQ connection closed")
        else:
            logger.info("RabbitMQ connection already closed. No action taken.")

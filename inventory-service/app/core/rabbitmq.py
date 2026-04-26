import aio_pika
import json

RABBITMQ_URL = "amqp://guest:guest@localhost/"


class RabbitMQ:

    connection = None
    channel = None

    @classmethod
    async def connect(cls):
        cls.connection = await aio_pika.connect_robust(RABBITMQ_URL)
        cls.channel = await cls.connection.channel()

    @classmethod
    async def consume(cls, queue_name: str, callback):
        queue = await cls.channel.declare_queue(queue_name, durable=True)

        async with queue.iterator() as queue_iter:
            async for message in queue_iter:
                async with message.process():
                    data = json.loads(message.body.decode())
                    await callback(data)

    @classmethod
    async def publish(cls, queue_name: str, message: dict):
        await cls.channel.default_exchange.publish(
            aio_pika.Message(body=json.dumps(message).encode()),
            routing_key=queue_name
        )
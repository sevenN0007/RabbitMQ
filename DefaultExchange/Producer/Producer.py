# python -m DefaultExchange.Producer.Producer
import time
import itertools
from datetime import datetime

import pika

from DefaultExchange.config.settings import RABBITMQ_HOST, QUEUE_NAME, MESSAGE_INTERVAL


def main():
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host=RABBITMQ_HOST)
    )
    channel = connection.channel()
    channel.queue_declare(queue=QUEUE_NAME, durable=False)

    print(f"[Producer] Підключено до {RABBITMQ_HOST}")
    print(f"[Producer] Черга: {QUEUE_NAME}")
    print(f"[Producer] Інтервал: {MESSAGE_INTERVAL} c\n")

    for i in itertools.count(start=1):
        message = f"Привіт,повідомлення #{i} | час: {datetime.now().strftime('%H:%M:%S')}"

        channel.basic_publish(
            exchange="",
            routing_key=QUEUE_NAME,
            body=message.encode("utf-8"),
        )

        print(f"[Producer] Відправлено: {message}")
        time.sleep(MESSAGE_INTERVAL)


if __name__ == "__main__":
    main()

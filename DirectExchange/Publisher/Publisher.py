# python -m DirectExchange.Publisher.Publisher
import pika
import time
import random

RABBITMQ_HOST = "localhost"
EXCHANGE_NAME = "weekdays_direct"

DAYS = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
]


def main():
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(RABBITMQ_HOST)
    )
    channel = connection.channel()

    print("[Publisher] Надсилання тестових повідомлень...\n")

    i = 1
    while True:
        routing_key = random.choice(DAYS)
        message = f"[#{i}] Повідомлення для {routing_key}"

        channel.basic_publish(
            exchange=EXCHANGE_NAME,
            routing_key=routing_key,
            body=message.encode("utf-8")
        )

        print(f"[Publisher] Надіслано {routing_key}: {message}")
        i += 1
        time.sleep(2)


if __name__ == "__main__":
    main()

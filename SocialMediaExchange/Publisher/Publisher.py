# python -m SocialMediaExchange.Publisher.Publisher
import pika
import time
import random
from datetime import datetime

RABBITMQ_HOST = "localhost"
EXCHANGE_NAME = "social_media_exchange"

USERS = ["101", "202", "303"]
ACTIONS = ["create", "update", "delete"]


def main():
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host=RABBITMQ_HOST)
    )
    channel = connection.channel()

    print("[Publisher] Надсилання подій соціальної мережі...\n")
    i = 1

    while True:
        user_id = random.choice(USERS)
        action = random.choice(ACTIONS)

        routing_key = f"post.{user_id}.{action}"
        message = (
            f"[#{i}] ідентифікатор_користувача={user_id}, дія={action}, "
            f"час={datetime.now().strftime('%H:%M:%S')}"
        )

        channel.basic_publish(
            exchange=EXCHANGE_NAME,
            routing_key=routing_key,
            body=message.encode("utf-8")
        )

        print(f"[Publisher] Надіслано до ключа='{routing_key}': {message}")
        i += 1
        time.sleep(2)  


if __name__ == "__main__":
    main()

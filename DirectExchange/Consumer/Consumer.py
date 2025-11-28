# python -m DirectExchange.Consumer.Consumer Monday
# python -m DirectExchange.Consumer.Consumer Sunday

import pika
import sys

RABBITMQ_HOST = "localhost"
EXCHANGE_NAME = "weekdays_direct"


def main():
    if len(sys.argv) < 2:
        print("Використання: python -m DirectExchange.Consumer.Consumer Monday")
        return

    day = sys.argv[1]  # routing key
    queue_name = f"{day.lower()}_queue"

    connection = pika.BlockingConnection(
        pika.ConnectionParameters(RABBITMQ_HOST)
    )
    channel = connection.channel()

    channel.queue_declare(queue=queue_name, durable=False)

    print(f"[Consumer:{day}] Черга '{queue_name}'\n")

    def callback(ch, method, properties, body):
        print(f"[Consumer:{day}] Отримано: {body.decode('utf-8')}")

    channel.basic_consume(
        queue=queue_name,
        on_message_callback=callback,
        auto_ack=True
    )

    channel.start_consuming()


if __name__ == "__main__":
    main()

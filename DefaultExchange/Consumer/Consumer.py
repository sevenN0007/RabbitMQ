# python -m DefaultExchange.Consumer.Consumer
import pika

from DefaultExchange.config.settings import RABBITMQ_HOST, QUEUE_NAME

message_counter = 0


def callback(ch, method, properties, body):
    global message_counter
    message_counter += 1
    print(f"[Consumer] Повідомлення #{message_counter}: {body.decode('utf-8')}")


def main():
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host=RABBITMQ_HOST)
    )
    channel = connection.channel()
    channel.queue_declare(queue=QUEUE_NAME, durable=False)

    print(f"[Consumer] Підключено до {RABBITMQ_HOST}")
    print(f"[Consumer] Черга: {QUEUE_NAME}\n")

    channel.basic_consume(
        queue=QUEUE_NAME,
        on_message_callback=callback,
        auto_ack=True,
    )

    channel.start_consuming()


if __name__ == "__main__":
    main()

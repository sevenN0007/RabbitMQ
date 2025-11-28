# python -m SocialMediaExchange.Consumer.Consumer 101
import pika
import sys

RABBITMQ_HOST = "localhost"
EXCHANGE_NAME = "social_media_exchange"


def main():

    user_id = sys.argv[1]
    queue_name = f"user_{user_id}_activity_queue"
    routing_key_pattern = f"post.{user_id}.*"

    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host=RABBITMQ_HOST)
    )
    channel = connection.channel()

    channel.exchange_declare(
        exchange=EXCHANGE_NAME,
        exchange_type="topic",
        durable=False
    )
    channel.queue_declare(queue=queue_name, durable=False)
    channel.queue_bind(
        exchange=EXCHANGE_NAME,
        queue=queue_name,
        routing_key=routing_key_pattern
    )

    print(f"[Consumer:{user_id}] Читає з черги '{queue_name}' "
          f"(зв’язок: '{routing_key_pattern}')\n")

    message_counter = 0

    def callback(ch, method, properties, body):
        nonlocal message_counter
        message_counter += 1
        print(f"[Consumer:{user_id}] Отримано повідомлення #{message_counter}: "
              f"ключ='{method.routing_key}', дані='{body.decode('utf-8')}'")

    channel.basic_consume(
        queue=queue_name,
        on_message_callback=callback,
        auto_ack=True
    )

    channel.start_consuming()


if __name__ == "__main__":
    main()

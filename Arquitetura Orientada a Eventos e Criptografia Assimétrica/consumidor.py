import pika
import json

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

channel.queue_declare(queue='leilao_iniciado')
channel.queue_declare(queue='leilao_finalizado')

def callback(ch, method, properties, body):
    msg = json.loads(body.decode())
    print(f"[x] Mensagem recebida da fila {method.routing_key}: {msg}")

channel.basic_consume(queue='leilao_iniciado', on_message_callback=callback, auto_ack=True)
channel.basic_consume(queue='leilao_finalizado', on_message_callback=callback, auto_ack=True)

print(" [*] Esperando mensagens. CTRL+C para sair")
channel.start_consuming()

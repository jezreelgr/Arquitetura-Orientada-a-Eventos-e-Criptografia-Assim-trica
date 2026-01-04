import pika
import time

# Conexão com RabbitMQ
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

# Criar exchange do tipo 'direct'
channel.exchange_declare(exchange='leiloes', exchange_type='direct')

# Função para publicar evento
def publicar_evento(leilao_id, mensagem):
    routing_key = f"leilao_{leilao_id}"
    channel.basic_publish(
        exchange='leiloes',
        routing_key=routing_key,
        body=mensagem
    )
    print(f"[Notificação] Enviado para {routing_key}: {mensagem}")

# Exemplo de envio de mensagens
for i in range(1, 3):
    publicar_evento(i, f"Lance validado no leilão {i}")
    time.sleep(1)

connection.close()

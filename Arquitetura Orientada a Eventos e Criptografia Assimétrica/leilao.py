import datetime
import json
import time
import pika
import sys
import os
import random


connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='localhost'))
channel = connection.channel()


evento = [
    {
        "id": 1,
        "descricao": "iphone",
        "data_inicio": datetime.datetime.now() + datetime.timedelta(seconds=4),
        "data_fim": datetime.datetime.now() + datetime.timedelta(seconds=7),
        "status": "pendente"
    },
    {
        "id": 2,
        "descricao": "pc gamer",
        "data_inicio": datetime.datetime.now() + datetime.timedelta(seconds=12),
        "data_fim": datetime.datetime.now() + datetime.timedelta(seconds=20),
        "status": "pendente"
    }
]


channel.queue_declare(queue='leilao_iniciado')
channel.queue_declare(queue='leilao_finalizado')

while True:
    agora = datetime.datetime.now()

    for leilao in evento:

        # Início do leilão
        if leilao['status'] == 'pendente' and agora >= leilao['data_inicio']:
            leilao['status'] = 'ativo'
            print(f"Leilão {leilao['id']} iniciado")
            
            # Mensagem de início
            mensagem = {
                "id_leilao": leilao['id'],
                "descricao": leilao['descricao'],
                "data_inicio": leilao['data_inicio'].isoformat(),
                "data_fim": leilao['data_fim'].isoformat()
            }
            channel.basic_publish(
                exchange='',
                routing_key='leilao_iniciado',
                body=json.dumps(mensagem).encode('utf-8')
            )

        # Fim do leilão
        elif leilao['status'] == 'ativo' and agora >= leilao['data_fim']:
            leilao['status'] = 'encerrado'
            print(f"Leilão {leilao['id']} finalizado")
            
            # Mensagem de fim
            mensagem = {
                "id_leilao": leilao['id'],
                "descricao": leilao['descricao']
            }
            channel.basic_publish(
                exchange='',
                routing_key='leilao_finalizado',
                body=json.dumps(mensagem).encode('utf-8')
            )

        time.sleep(1)

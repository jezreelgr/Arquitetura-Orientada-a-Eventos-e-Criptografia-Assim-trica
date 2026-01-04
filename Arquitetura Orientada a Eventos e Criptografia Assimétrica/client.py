import pika
import json
from Crypto.PublicKey import RSA
from Crypto.Hash import SHA256
from Crypto.Signature import pkcs1_15
import base64
import sys


# Conexão com RabbitMQ
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()


if len(sys.argv) > 1:
    CLIENTE_ID = sys.argv[1]  # Pega o primeiro argumento (ex: "cliente_01")
else:
    print("ERRO: ID do cliente não fornecido na linha de comando.")
    print("Uso: python cliente.py <id_do_cliente>")
    sys.exit(1)

leiloes_conhecidos = {}
    
# Criar exchange do tipo 'direct'
channel.exchange_declare(exchange='leiloes', exchange_type='direct')

# Fila exclusiva para este cliente
result = channel.queue_declare(queue='', exclusive=True)
queue_name = result.method.queue

# Leilões de interesse
leiloes_interesse = ['1', '2']  # Cliente interessado nos leilões 1 e 2

# Bind da fila do cliente para os leilões de interesse
for leilao_id in leiloes_interesse:
    channel.queue_bind(exchange='leiloes', queue=queue_name, routing_key=f"leilao_{leilao_id}")

print(f"[Cliente] Esperando mensagens para leilões: {leiloes_interesse}")

############################################################
key = RSA.generate(2048)
private_key = key.export_key()
with open(f"private_{CLIENTE_ID}.bin", "wb") as f:
    f.write(private_key)

public_key = key.publickey().export_key()
with open(f"public_{CLIENTE_ID}.bin", "wb") as f:
    f.write(public_key)

############################################################

# Callback para receber mensagens
def callback(ch, method, properties, body):
    print(f"[Cliente] Recebido {body.decode()} na fila {method.routing_key}")

channel.basic_consume(queue=queue_name, on_message_callback=callback, auto_ack=True)

# Garantir que a fila existe
channel.queue_declare(queue='leilao_iniciado')


msg = b'SistemasDistribuidos2025.2'
chave = RSA.import_key(open(f'private_{CLIENTE_ID}.bin').read())
aga = SHA256.new(msg)
assinatura = pkcs1_15.new(chave).sign(aga)



def callback_inicio_leilao(ch, method, properties, body):
    msg = body.decode('utf-8')
    data = json.loads(msg)
    id_leilao = data.get('id_leilao')
    descricao = data.get('descricao')
    
    # Armazena no dicionário local
    leiloes_conhecidos[id_leilao] = descricao
    
    print(f"\n NOVO LEILÃO INICIADO!")
    print(f"   ID: {id_leilao}")
    print(f"   Descrição: {descricao}")
    print(f"   Data início: {data.get('data_inicio')}")
    print(f"   Data fim: {data.get('data_fim')}")
    print("-" * 50)

channel.basic_consume(queue='leilao_iniciado', on_message_callback=callback_inicio_leilao, auto_ack=True)


def dar_lance(id_leilao, valor):
    if id_leilao not in leiloes_interesse:
        print(f"Erro: Leilão '{id_leilao}' não existe!")
        print(f"   Leilões disponíveis: {', '.join(leiloes_interesse.keys())}")
        return
    
    if valor <= 0:
        print(f"Erro: Valor do lance deve ser maior que zero!")
        return
    
    assinatura_base64 = base64.b64encode(assinatura).decode('utf-8')

    dados_do_lance = {
        "id_usuario": CLIENTE_ID,
        "id_leilao": id_leilao,
        "valor_do_lance": valor,
        "assinatura": assinatura_base64 
    }
    
    try:
        connection_envio = pika.BlockingConnection(
            pika.ConnectionParameters(host='localhost')
        )
        canal_envio = connection_envio.channel()

        canal_envio.queue_declare(queue='lance_realizado')
        mensagem_json = json.dumps(dados_do_lance)
        canal_envio.basic_publish(exchange='',routing_key='lance_realizado',body=mensagem_json.encode('utf-8')        )
        connection_envio.close()

        print(f" Lance de R${valor} enviado para o leilão {id_leilao} ({leiloes_conhecidos[id_leilao]})")
        print(f"   Aguardando validação do servidor...")

    except Exception as e:
        print(f" Erro ao enviar lance: {e}")



id_leilao = input("Digite o ID do leilão: ").strip()
valor_str = input("Digite o valor do lance: ").strip()
valor = float(valor_str)
dar_lance(id_leilao, valor)





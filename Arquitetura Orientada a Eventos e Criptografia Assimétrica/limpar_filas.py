"""
Limpa todas as filas usadas pelo leilão
- Use antes de iniciar leilao.py, lance.py ou notificacao.py
"""

import pika

RABBIT_URL = "amqp://guest:guest@localhost:5672/"
FILAS = [
    "leilao_iniciado",
    "leilao_finalizado",
    "lance_realizado",
    "lance_validado",
    # Se já houver filas específicas de leilão
    "leilao_1",
    "leilao_2"
]

# Conexão
conexao = pika.BlockingConnection(pika.URLParameters(RABBIT_URL))
canal = conexao.channel()

# Deletar filas
for fila in FILAS:
    try:
        canal.queue_delete(queue=fila)
        print(f"❌ Fila deletada: {fila}")
    except Exception as e:
        print(f"⚠️ Não foi possível deletar {fila}: {e}")

# Deletar exchange
try:
    canal.exchange_delete(exchange='leiloes')
    print("❌ Exchange deletado com sucesso!")
except Exception as e:
    print(f"⚠️ Não foi possível deletar exchange 'leiloes': {e}")

# Fechar conexão
conexao.close()
print("✅ Limpeza concluída!")

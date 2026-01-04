from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
from Crypto.PublicKey import RSA

# Carregar chave pública do cliente
with open(f"public_{CLIENTE_ID}.bin", "rb") as f:
    public_key = RSA.import_key(f.read())

hash_lance = SHA256.new(json.dumps(mensagem["lance"]).encode('utf-8'))

try:
    pkcs1_15.new(public_key).verify(hash_lance, bytes.fromhex(mensagem["assinatura"]))
    print("Assinatura válida!")
except (ValueError, TypeError):
    print("Assinatura inválida!")

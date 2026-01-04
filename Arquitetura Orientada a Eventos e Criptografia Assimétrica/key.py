from Crypto.PublicKey import RSA

key = RSA.generate(2048)
p_key = key.publickey().export_key()
priv_key = key.export_key()

# Salva a chave privada
with open("private.pem", "wb") as f:
	f.write(priv_key)

# Salva a chave pública
with open("public.pem", "wb") as f:
	f.write(p_key)

# Imprime as chaves no console
print(p_key)
print(priv_key)
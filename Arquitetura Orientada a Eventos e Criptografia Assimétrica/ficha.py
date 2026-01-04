lista = [1,2,4,5,6,7,10]

for i in range(10):
   valor = int(input("digite um valor: "))
   lista.append(valor)

print(lista)

aux =  int(input("insira um numero para efetuar a contagem: "))
cont = 0

for i in lista:
   if(aux == i):
      cont = cont + 1

print(cont)
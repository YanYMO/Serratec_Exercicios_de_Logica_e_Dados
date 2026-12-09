lista = []
while len(lista) < 10:
    numero = int(input("Insira 10 números: "))
    lista.append(numero)
print(lista[::-1])

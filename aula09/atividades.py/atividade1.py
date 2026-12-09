# 1)Analise a tupla
#
# Faça um programa que informe:
# Quantidade de elementos:
# Maior número:
# Menor número:
# Soma:
# Média:
# Quantidade de pares:
# Quantidade de ímpares:
# Quantidade de números maiores que 20:
# Quantidade de números menores que 10:

numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)

quantidade = len(numeros)
maior = max(numeros)
menor = min(numeros)
soma = sum(numeros)
media = sum(numeros) / len(numeros)
pares = [num for num in numeros if num % 2 == 0]
impares = [num for num in numeros if num % 2 != 0]
maior20 = [num for num in numeros if num > 20]
menor10 = [num for num in numeros if num < 10]

print(f"Quantidade: {quantidade}")
print(f"Maior: {maior}")
print(f"Menor: {menor}")
print(f"Soma: {soma}")
print(f"Media: {media}")
print(f"Pares: {pares}")
print(f"Ímpares: {impares}")
print(f"Maior que 20: {maior20}")
print(f"Menor que 10: {menor10}")

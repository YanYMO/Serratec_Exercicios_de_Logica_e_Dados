lista = [10, 40, 20, 30]
soma = 0
maior = 0

for i in lista:
    soma += i
    # if i > maior:
    #    maior = i
    maior = max(lista)
print(f"A soma de todos os números é: {soma}")
print(f"O maior número da lista é: {maior}")

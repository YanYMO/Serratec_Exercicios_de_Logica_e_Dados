# Faça um programa para imprimir:
# 1
# 2 2
# 3 3 3
# 4 4 4 4
# ...
# n n n n n n n n
# Para um n informado pelo usuário. Use uma função que receba um valor n inteiro e imprima até a n-ésima linha.

# def imprimir(n):
#     for i in range(1, n + 1):
#         print ([i] * i)
#
# n = int(input())
# imprimir(n)

numero = int(input("Digite o número desejado: "))


def contador(n):
    for i in range(1, n + 1): # [1, 2, 3, 4, 5 ...] variavel[1][5]
        for j in range(i):
            print(i, end=" ")
        print()

contador(numero)

# [1]
# [1, 2]
# [1, 2, 3]
# [1, 2, 3, 4]
# [1, 2, 3, 4, 5]
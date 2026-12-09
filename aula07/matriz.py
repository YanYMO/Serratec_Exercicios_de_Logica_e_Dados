matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
matriz.append([10, 20, 30])
print(matriz)

for linha in matriz:
    for coluna in linha:
        print(coluna)

teste = [11, 22, 33, 44]

for linha in range(len(matriz)):
    matriz[linha].append(teste[linha])
    print(matriz[linha])

frutas = ["morango", "tangerina", "abacaxi", "uva"]

for i in range(len(frutas)):
    print(i, frutas[i])

for i, fruta in enumerate(frutas):
    print(1, fruta)

for fruta in enumerate(frutas):
    print(fruta)

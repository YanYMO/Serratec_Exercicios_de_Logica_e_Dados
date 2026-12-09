palavra = input("Digite uma palavra: ").lower().strip()
tamanho = len(palavra)
invertida = ""

for i in range(tamanho, 0, -1):
    invertida += palavra[i-1]

if palavra == invertida:
    print(f"Palavra incial: {palavra}")
    print(f"A palavra {invertida} é palindroma!")
else:
    print(f"Palavra incial: {palavra}")
    print(f"A palavra {invertida} não é palindroma!")


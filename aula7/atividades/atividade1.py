produtos = ["Fogão", " Geladeira", "Kindle", "Som"]

for i in range(len(produtos)):
    palavra = produtos.pop(i).upper().replace(" ", "")
    produtos.insert(i, palavra)

print(produtos)

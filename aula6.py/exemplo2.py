nomes = ["Ana", "Roberto", "Carlos", "Sandro"]

procurar = input("Digite o nome a ser procurado: ")

for i in nomes:
    if procurar.upper() == i.upper():
        print(f"Nome {procurar} encontrado!")
        break
else:
    print("Nome não encontrado!")

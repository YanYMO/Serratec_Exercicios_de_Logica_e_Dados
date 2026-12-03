paises = ["Brasil", "França", "Alemanha", "Irã", "Chile"]

pais = input("Digite o nome de um país: ")

for item in paises:
    if item.upper() == pais.upper():
        print(f"O pais, {pais.capitalize()} existe na lista!")
        break
else:
    print(f"O país, {pais.capitalize()} não existe na lista!")

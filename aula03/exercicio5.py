nome = input("Digite o nome: ")
idade = int(input("Digite a idade: "))
condicao = input(
    "Digite a condição especial (deficiente, gestante ou nenhuma): "
).lower()

if idade > 65 or condicao == "deficiente" or condicao == "gestante":
    print("Fila preferencial")
else:
    print("Fila comum")

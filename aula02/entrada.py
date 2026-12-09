nome = input("Digite o seu nome: ")
idade = int(input("Digite sua idade: "))
altura = float(input("Digite sua altura: "))

print(nome, idade)
print(type(nome), type(idade))

print(f"{nome} tem {idade} anos de idade.")
print(
    "O seu nome é %s, você tem a idade de %d e a altura de %.2f" % (nome, idade, altura)
)

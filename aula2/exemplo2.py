nome = "Yan"
idade = 27
email = "yan@email.com"
# salario = "Nenhum ;-;"
empregado = True

nota1 = 8
nota2 = 9
media = (nota1 + nota2) / 2

if empregado:
    print("O " + nome + " está empregado? " + "Sim")
else:
    print("O " + nome + " está empregado? " + "Não")


print(type(nome), type(idade))

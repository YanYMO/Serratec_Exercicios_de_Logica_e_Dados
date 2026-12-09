idade = int(input("Insira sua idade: "))

if idade < 16 and idade > 0:
    print("Não pode votar!")
elif idade >= 16 and idade < 18 or idade > 70:
    print("Voto opcional!")
elif idade <= 0:
    print("Você inseriu uma idade inválida!")
else:
    print("Voto obrigatório!")

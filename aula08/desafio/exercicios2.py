import os

os.system("clear")
produto = []
quantidade = []
sair = False

while True:
    try:
        nome_produto = input("\nDigite o nome do produto: ").title()
        if len(nome_produto.strip()) == 0:
            raise ValueError("Nome inserido sem caracteres!")
        else:
            produto.append(nome_produto)

        qtd_produto = int(input("Digite a quantidade do produto: "))
        if qtd_produto < 0 or qtd_produto > 1000:
            raise ValueError("Quantidade, não pode ser menor que 0 ou maior que 1000!")
        else:
            quantidade.append(qtd_produto)

        while True:
            opcao = input("\nDeseja cadastrar mais produtos? (S / N): ").upper()
            if opcao == "N":
                sair = True
                break
            elif opcao == "S":
                break
            else:
                os.system("clear")
                print("Opção inválida!")
        os.system("clear")
        if sair == True:
            break
    except ValueError as error:
        os.system("clear")
        if "invalid literal for int() with base 10:" in str(error):
            print("Quantidade inserida não corresponde a um número inteiro!")
        else:
            print(error)
        print("\nTente novamente!")

os.system("clear")

for i in range(len(produto)):
    print(f"\n| {produto[i]} : qtd -> {quantidade[i]} unidades |")
print(f"\nTotal de produtos: {sum(quantidade)} unidades")

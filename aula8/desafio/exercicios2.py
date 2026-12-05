produto = []
quantidade = []

while True:
    try:
        nome_produto = input("\nDigite o nome do produto: ").title()
        if len(nome_produto.strip()) == 0:
            raise ValueError("Nome inserido sem caracteres!")
        else:
            produto.append(nome_produto)

        qtd_produto = int(input("Digite a quantidade do produto: "))
        if qtd_produto < 0 or qtd_produto > 1000:
            raise ValueError(
                f"Quantidade {qtd_produto}, não pode ser menor que 0 ou maior de 1000!"
            )
        else:
            quantidade.append(qtd_produto)

        sair = False
        while True:
            opcao = input("\nDeseja cadastrar mais produtos? (S / N): ").upper()
            if opcao == "N":
                sair = True
                break
            elif opcao == "S":
                break
            else:
                print("Opção inválida!")
        if sair == True:
            break
    except ValueError as error:
        if "invalid literal for int() with base 10:" in str(error):
            print("Quantidade inserida não corresponde a um número inteiro!")
        else:
            print(error)

for i in range(len(produto)):
    print(f"\n| {produto[i]} : qts -> {quantidade[i]} |")
print(f"\nTotal de produtos: {sum(quantidade)}")

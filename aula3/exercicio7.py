valorpao = 0.50
valorbroa = 5.00
qtdpao = int(input("Digitar a quantidade de pão vendido: "))
qtdbroa = int(input("Digitar a quantidade de broa vendida: "))

vendapao = float(valorpao * qtdpao)
vendabroa = float(valorbroa * qtdbroa)

totalvenda = float(vendapao + vendabroa)
print(f"Hoje o total de vendas: R$ {totalvenda:.2f}".replace(".", ","))
print(f"Para poupança R$ {totalvenda * 0.10:.2f}".replace(".", ","))

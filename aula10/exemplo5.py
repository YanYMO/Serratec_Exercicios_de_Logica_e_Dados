def calcular_comissao(lista):
    comissao_quant_venda = 20 * len(lista)
    comissao_percentual = 0.01 * sum(lista)

    return comissao_percentual, comissao_quant_venda


vendas = [200, 500, 1000, 2000, 5000, 3000]

comissao = calcular_comissao(vendas)
comissao1, comissao2 = calcular_comissao(vendas)

print(f"Comissão por quantidade de vendas -> R$ {comissao[0]:.2f} reais")
print(f"Comissão por percentual de vendas -> R$ {comissao[1]:.2f} reais")
print(f"Comissão total -> R$ {(comissao[0] + comissao[1]):.2f} reais")

def calcular_comissao(lista):
    comissao_quant_venda = 20 * len(lista)
    comissao_percentual = 0.01 * sum(lista)

    return comissao_percentual, comissao_quant_venda


vendas = {
    "Carlos": [200, 600, 1000, 2000, 5000, 3000],
    "Ana": [800, 100, 1000, 2000, 5000, 3000],
    "Adriana": [100, 400, 1000, 2000, 5000, 3000],
    "Alberto": [250, 200, 1000, 2000, 5000, 3000],
}

for vendedor in vendas:
    comissao1, comissao2 = calcular_comissao(vendas[vendedor])

    print("---------------------------------------")
    print(f"Vendedor: {vendedor}")
    print(f"Comissão por quantidade = R$ {comissao1:.2f}")
    print(f"Comissão por percentual = R$ {comissao2:.2f}")

# 5) Uma empresa paga R$10.00 por hora normal trabalhada e R$ 15.00 por hora extra. 
# Escreva um algoritmo que leia o total de horas normais trabalhadas e o total de horas
# extras trabalhadas por um empregado em um ano e calcule o salário anual deste trabalhador. 
# Exemplo: Entrada:  Digite o número de horas trabalhadas no ano: 1760 
# Digite o número de horas extras trabalhadas no ano: 400 
# Saída: Seu salário anual é de: R$ 2360

valor_hora = 10.00
valor_extra = 15.00
horas = float(input("Entre com suas horas trabalhadas no ano: "))
extras = float(input("Entre com suas horas extras trabalhadas: "))
salario_anual = (valor_hora * horas + valor_extra * extras)

print(f"Seu salário anual é: R$ {salario_anual:.2f}")
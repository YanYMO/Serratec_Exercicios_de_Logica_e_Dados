meses = [
    "Janeiro",
    "Fevereiro",
    "Março",
    "Abril",
    "Maio",
    "Junho",
    "Julho",
    "Agosto",
    "Setembro",
    "Outubro",
    "Novembro",
    "Dezembro",
]

temperatura = []

for i in range(12):
    temp = float(input(f"Temperatura média de {meses[i]}: "))
    temperatura.append(temp)

media_anual = sum(temperatura) / len(temperatura)

print(f"\nMédia anual: {media_anual:.2f}ºC")
print("\nMeses com temperatura acima da média anual:")

for i in range(12):
    if temperatura[i] > media_anual:
        print(f"{i + 1} - {meses[i]}: {temperatura[i]:.1f}ºC")

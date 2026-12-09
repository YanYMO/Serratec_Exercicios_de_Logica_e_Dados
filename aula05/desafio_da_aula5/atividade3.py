soma = 0
contador = 0
continuar = "S"

while continuar in ("S", "s"):
    numero = float(input("Digite um número: "))
    soma += numero
    contador += 1
    continuar = input("Deseja continuar? (S/s para sim): ")

media = soma / contador

print(f"\nTotal de números digitados: {contador}")
print(f"Total dos números: {soma}")
print(f"Média: {media:.2f}")
try:
    numero = int(input("Digite um numero: "))
    print(100 / numero)
    print("Continuação do programa...")
except ZeroDivisionError:
    print("Não é possível dividir por zero!")
except ValueError:
    print("Não é possível dividir por letras!")
except Exception:
    print("Ocorreu um erro inesperado!")
print("Fim do programa!")

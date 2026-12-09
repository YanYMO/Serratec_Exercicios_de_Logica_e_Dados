try:
    temp = int(input("Insira uma temperatura em °C: "))
    if temp < -50 or temp > 60:
        raise Exception("Temperatura não deve ser menor que -50°C ou maior que 60°C.")
    else:
        print("Temperatura válida!")
except ValueError:
    print("Caracteres inválidos! Digite somente números inteiros.")
except Exception as erro:
    print(erro)
print("Fim do programa!")

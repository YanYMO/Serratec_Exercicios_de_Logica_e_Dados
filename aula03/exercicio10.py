peso = float(input("Insira seu peso: "))
altura = float(input("Insira sua altura: "))
calc_IMC = peso / (altura) ** 2

print(f"Seu IMC é {calc_IMC:.1f}")

match calc_IMC:
    case _ if calc_IMC < 18.5:
        print("Você está abaixo do peso normal!")
    case _ if calc_IMC >= 18.5 and calc_IMC < 24.9:
        print("Você está no seu peso normal!")
    case _ if calc_IMC >= 25 and calc_IMC < 29.9:
        print("Você está com excesso de peso!")
    case _ if calc_IMC >= 30 and calc_IMC < 34.9:
        print("Você está com obesidade classe I!")
    case _ if calc_IMC >= 35 and calc_IMC < 39.9:
        print("Você está com obesidade classe II!")
    case _ if calc_IMC >= 40:
        print("Você está com obesidade classe III")

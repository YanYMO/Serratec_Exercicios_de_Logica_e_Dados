try:
    idade = int(input("Digite sua idade: "))
    if idade < 0 or idade > 130:
        raise Exception("A idade digitada está fora do range")
    else:
        print(f"Sua idade é, {idade} anos")
except ValueError:
    print("Tipo de caractere inválido, digite apenas números")
except Exception as error:
    print(type(error).__name__, ":", error)
    print(error.args[0])
    print(str(error))
finally:
    print("F")
print("Fim do programa")

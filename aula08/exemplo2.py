try:
    numeros = [20, 40, 19]
    print(numeros[3])
except IndexError:
    print("Tentativa de acesso a indisse fora do vetor!")
finally:
    print("Fechar os arquivos e encerrar conexão com banco de dados!")
print("Fim do programa!")

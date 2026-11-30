num1 = int(input('Digite o primeiro número: '))
num2 = int(input('Digite o segundo número: '))

if num1 != 0 and num2 != 0:
    if num1 % num2 == 0 or num2 % num1 == 0:
        print('É multiplo')
    else:
        print('Não é multiplo')  
else:
    print('O unico multiplo de 0 é 0')
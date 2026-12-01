nota1 = float(input("Inserir nota 1:"))
nota2 = float(input("Inserir nota 2:"))
nota3 = float(input("Inserir nota 3:"))
nota4 = float(input("Inserir nota 4:"))

media = (nota1 + nota2 + nota3 + nota4) / 4

if media >= 7:
    print("Aprovado")
else:
    print("Reprovado")

bolsotron = 0
lulatron = 0
branco = 0
nulo = 0
votos = 0

while True:
    voto = 0
    print("-----------------------------------------")
    print("Vote no seu candidato!\n")
    print("Bolsotron, digite                - (1)")
    print("Lulatron, digite                 - (2)")
    print("Voto em branco, digite           - (3)")
    print("Para finalizar a votação, digite - (0)")
    voto = int(input("\nSeu voto: "))
    print("-----------------------------------------")

    if voto in (1, 2, 3):
        votos += 1
        match voto:
            case 1:
                bolsotron += 1
            case 2:
                lulatron += 1
            case 3:
                branco += 1
    elif voto == 0:
        break
    else:
        nulo += 1
        print("\nVoto anulado!\n")

borcentagem = bolsotron / votos * 100
lurcentagem = lulatron / votos * 100
brancentagem = branco / votos * 100
nulcentagem = nulo / votos * 100

print("-----------------------------------------")
print("Totalização de votos:\n")
print(f"Total de votos: {votos}")
print(f"Votos no candidato => Bolsotron = {bolsotron} votos e {borcentagem:.2f}")
print(f"Votos no candidato => Lulatron  = {lulatron} votos e {lurcentagem:.2f}")
print(f"Votos Brancos                   = {branco} votos e {brancentagem:.2f}")
print(f"Votos Nulos                     = {nulo} votos e {nulcentagem:.2f}")
print("-----------------------------------------")

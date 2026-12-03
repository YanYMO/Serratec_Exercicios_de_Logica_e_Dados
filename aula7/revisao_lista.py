paises = ["Brasil", "Estados Unidos", "China", "Bolívia, Cuba"]
print(paises)
pais = input("Insira o país que será removido da lista acima: ").title()

# for i in paises:
#    if i == pais.title():
#        paises.remove(i)
#        break
# else:
#    print("Pais não disponível na lista!")
# print(paises)

if pais in paises:
    paises.remove(pais)
else:
    print("País não encontrado!")
print(paises)

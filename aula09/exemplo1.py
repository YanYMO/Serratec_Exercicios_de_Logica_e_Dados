pessoa = ("João", 23, "Solteito", ("Programador", "Java"))

print(type(pessoa))
print(len(pessoa))
print(pessoa[0], pessoa[1], pessoa[2], pessoa[3], pessoa[3][0])

print(id(pessoa))
pessoa_antiga = pessoa
pessoa = pessoa + ("joao@gmail.com",)

print(id(pessoa))
print(id(pessoa_antiga))

print(pessoa)
print(pessoa_antiga)

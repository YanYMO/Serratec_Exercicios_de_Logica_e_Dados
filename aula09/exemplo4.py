aluno = {"nome": "Antônio", "idade": 5, "curso": "Programação"}

print(aluno)
print(aluno["nome"])
print(aluno["idade"])
print(aluno["curso"])

aluno["peso"] = 80
aluno["ativo"] = True

print(aluno)

for a in aluno.values():
    print(f"{a}")

for chave, item in aluno.items():
    print(chave, item)

aluno.update({"bairro": "centro", "uf": "RJ"})

print(aluno.keys())

for chave, item in aluno.items():
    print(chave, item)

print(aluno.get("nome"))

aluno2 = {}
aluno2["nome"] = input("Digite seu nome: ")
aluno2["idade"] = int(input("Digite sua idade: "))
aluno2["curso"] = input("Digite seu curso: ")
print(aluno2)

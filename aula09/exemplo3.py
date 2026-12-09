funcionarios = (
    ("Ana", 5000),
    ("Cristina", 9000),
    ("Arthur", 3500)
)

for f in funcionarios:
    print(f)
    print(f[0])
    print(f[1])

soma = 0
for i in funcionarios:
    soma += i[1]
print(soma)

soma2 = sum(fun[1] for fun in funcionarios)
print(soma2)

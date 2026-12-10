import os
import json

lista_arquivos = os.listdir("\\curso")
print(lista_arquivos)

text = '{"nome" : "Roni", "curso" : "Programação"}'
aluno = json.loads(text)
print(aluno)

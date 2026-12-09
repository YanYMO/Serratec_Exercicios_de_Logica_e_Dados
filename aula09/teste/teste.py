import json
from pathlib import Path

caminho_perfil = Path(__file__).with_name("perfil.json")

with caminho_perfil.open(encoding="utf-8") as arquivo:
    perfil = json.load(arquivo)

primeira = perfil["perfis"][2]
print(
    json.dumps(
        {"nome": primeira["nome"], "idade": primeira["idade"]},
        ensure_ascii=False,
        indent=1,
    )
)

resumo = [{"nome": p["nome"], "idade": p["idade"]} for p in perfil["perfis"]]
print(json.dumps(resumo, ensure_ascii=False, indent=2))

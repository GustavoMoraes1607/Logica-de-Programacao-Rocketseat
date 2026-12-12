nomes = [
    "João",
    "Gustavo",
    "Iagor",
    "Bruno",
    "Afonso",
    "Guilherme",
    "José"
]

tabela = {}

for nome in nomes:
    qtd = len(nome)
    if qtd not in tabela:
        tabela[qtd] = []
    tabela[qtd].append(nome)

print(tabela)
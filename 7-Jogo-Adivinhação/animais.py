perguntas = [
    ["Seu animal gosta de bananas?", "macaco"],
    ["Seu animal é laranja?", "tigre"]
]
while True:
    print("Pense em um animal...")
    acertou = False
    for pergunta in perguntas:
        resposta = input(f"{pergunta[0]}(s/n): ")
        if resposta.lower() == "s":
            print(f"Você pensou em {pergunta[1]}!")
            acertou = True
            break

    if not acertou:
        animal = input("Desisto, em qual animal você pensou? ")
        novapergunta = input("Qual pergunta você faria para diferenciar este animal? ")
        perguntas.append([ novapergunta, animal ])

        resposta = input("Quer jogar novamente? (s/n): ")
        if resposta.lower() != "s":
            print("Ok, foi bom jogar com você!")
            break

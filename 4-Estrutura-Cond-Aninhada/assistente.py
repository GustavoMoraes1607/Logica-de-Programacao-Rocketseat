print("Olá, eu sou a sua assistente. Em que posso te ajudar hoje?")

comando = input("Digite um comando: ")

match comando:
    case "oi" | "olá":
        print("Oi, como vai você?")
    case "tchau":
        print("Tchau, foi bom falar com você.")
    case "piada":
        print("Sabe qual é o padroeiro de quem trabalha com TI?... O São Login.")
    case _:
        print("Desculpe, não entendi o comando.")
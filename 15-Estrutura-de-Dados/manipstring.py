frase = "   Hello, World!   "
# print(f"Primeira letra: {frase[0]}")
# print(f"Última letra: {frase[-1]}")
# print(f"Quantidade de caracteres: {len(frase)}")
# print()
# print(f"Maiúsculas: {frase.upper()}")
# print(f"Minúsculas: {frase.lower()}")
# print()
# print(f"Fatiando: {frase.split()}")
# print(f"Fatiando: {frase.split("o")}")
# print(f"Limpando espaços <>: {frase.strip()}")

def analisador_texto(texto):
    palavras = texto.split()
    num_palavras = len(palavras)
    num_caracteres = len(texto)
    num_caracteres_sem_espacos = num_caracteres - texto.count(" ")
    return num_palavras, num_caracteres, num_caracteres_sem_espacos

num_p, num_c, num_cse = analisador_texto(frase)
print(f"Num palavras: {num_p}")
print(f"Num cracteres: {num_c}")
print(f"Num caracteres sem espaço: {num_cse}")
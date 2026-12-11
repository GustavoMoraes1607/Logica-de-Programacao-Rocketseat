from collections import deque

# Pilhas (Stack) inserem e removem elementos do final. - LIFO
# O deque (double-ended queue) permite que você escolha de onde vai tirar o elemento.

def criar_pilha():
    return deque()

def insere_na_pilha(pilha, elemento):
    pilha.append(elemento)

def remove_da_pilha(pilha):
    return pilha.pop()

pilha = criar_pilha()
print(pilha)
insere_na_pilha(pilha, 1)
insere_na_pilha(pilha, 2)
insere_na_pilha(pilha, 3)
insere_na_pilha(pilha, 4)
insere_na_pilha(pilha, 5)
print(f"Removendo: {remove_da_pilha(pilha)}")
print(f"Removendo: {remove_da_pilha(pilha)}")
print(pilha)
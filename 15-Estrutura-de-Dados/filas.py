from collections import deque

# Filas (Queue) insere elementos no fim e remove do começo - FIFO
# O deque (double-ended queue) permite que você escolha de onde vai tirar o elemento.

def criar_fila():
    return deque()

def insere_na_fila(fila, elemento):
    fila.append(elemento)

def remove_da_fila(fila):
    return fila.popleft()

fila = criar_fila()
print(fila)
insere_na_fila(fila, 1)
insere_na_fila(fila, 2)
insere_na_fila(fila, 3)
insere_na_fila(fila, 4)
insere_na_fila(fila, 5)
print(f"Removendo: {remove_da_fila(fila)}")
print(f"Removendo: {remove_da_fila(fila)}")
print(fila)
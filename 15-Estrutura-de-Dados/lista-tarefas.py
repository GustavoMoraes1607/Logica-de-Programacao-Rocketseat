import os

tarefas = []

def adiciona_tarefa(tarefa):
    nova_tarefa = (tarefa, "pendente")
    tarefas.append(nova_tarefa)

def exibe_tarefas():
    if not tarefas:
        print("A lista está vazia")
        return
    for tarefa in tarefas:
        print(f"{tarefa[0]} - Status: {tarefa[1]}")

def concluir_tarefa(tarefa):
    global tarefas
    tarefas = [ (t[0], "concluída") if t[0] == tarefa else t for t in tarefas ]

def remover_tarefa(tarefa):
    global tarefas
    tarefas = [ t for t in tarefas if t[0] != tarefa ]

def buscar_tarefa(tarefa):
    resultado = [ t for t in tarefas if t[0] == tarefa ]
    if resultado:
        for titulo, status in resultado:
            print(f"Tarefa encontrada: {titulo} - Status: {status}")
    else:
        print(f"Tarefa não encontrada: {tarefa}")

while True: 

    os.system("cls")

    print("----- LISTA DE TAREFAS -----")
    print()
    print("O que você quer fazer agora?")
    print("1 - Ver sua lista de tarefas")
    print("2 - Adicionar uma nova tarefa")
    print("3 - Marcar como concluída")
    print("4 - Remover uma tarefa")
    print("5 - Buscar uma tarefa")
    print("0 - Sair")
    print()

    comando = int(input("Digite um comando: "))

    match comando:
        case 1:
            exibe_tarefas()
        case 2:
            tarefa = input("Qual tarefa deseja adicionar? ")
            adiciona_tarefa(tarefa)
        case 3:
            tarefa = input("Qual tarefa deseja concluir? ")
            concluir_tarefa(tarefa)
        case 4:
            tarefa = input("Qual tarefa deseja remover? ")
            remover_tarefa(tarefa)
        case 5:
            tarefa = input("Qual tarefa deseja buscar? ")
            buscar_tarefa(tarefa)
        case 0:
            break
        case _ :
            print("Digite um comando válido.")

    input("Pressione ENTER para continuar...")
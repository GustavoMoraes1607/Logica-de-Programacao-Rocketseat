from heapq import *

fila_prioridade = []

heappush(fila_prioridade, (1, "Situação crítica"))
heappush(fila_prioridade, (2, "Atendimento cliente VIP"))
heappush(fila_prioridade, (3, "Atendimento cliente regular"))
heappush(fila_prioridade, (4, "Responder e-mails"))

while fila_prioridade:
    prioridade, tarefa = heappop(fila_prioridade)
    print(f"Executando: {tarefa} - Prioridade: {prioridade}")
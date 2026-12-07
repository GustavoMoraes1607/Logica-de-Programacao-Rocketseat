nota = int(input("Insira a nota do aluno: "))

if nota >= 7:
    print("Parabéns, você foi aprovado!")
elif nota < 5:
    print("Reprovado.")
else:
    print("Recuperação.")
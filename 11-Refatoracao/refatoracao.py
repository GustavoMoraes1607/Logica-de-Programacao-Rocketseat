def calc_media(nota1, nota2):
    return (nota1 + nota2) / 2

def val_aprovacao(media):
    if media >= 7:
        return "Aprovado!!"
    else:
        return "Reprovado!!"

media1 = calc_media(7, 6)
print(f"Status: {val_aprovacao(media1)} | Média: {media1}")

media2 = calc_media(8, 9)
print(f"Status: {val_aprovacao(media2)} | Média: {media2}")

# CÓDIGO INICIAL:

# nota1 = 7
# nota2 = 6
# media = (nota1 + nota2) / 2
# if media >= 6:
#     print("Aprovado")
# else:
#     print("Reprovado")

# nota3 = 8
# nota4 = 9
# media2 = (nota3 - nota4) / 2
# if media2 > 6:
#     print("Aprovado")
# else:
#     print("Reprovado")
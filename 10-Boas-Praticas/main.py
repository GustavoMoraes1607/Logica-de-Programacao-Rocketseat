def calcular_media(notas):
    return sum(notas) / len(notas)

def verificar_aprovacao(media):
    if media >= 6:
        return "Aprovado"
    else:
        return "Reprovado"
    
# snake_case - funções e variáveis em Python.
# camelCase - usado em JS, Java, mas nãoe em Python.
# PascalCase - recomendado para nomes de classe em Python.
# kebab-case - não pode ser usado em variáveis.
# SCREAMING_SNAKE_CASE - usado para constantes em Python.


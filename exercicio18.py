def calcular_media(notas):
    if len(notas) == 0:
      return 0
    soma = sum(notas)
    quantidade = len(notas)
    return soma / quantidade
print(calcular_media([5, 6, 9]))
print(calcular_media([5, 6, 7]))
print(calcular_media([]))

def calcular_preço(preco):
    if preco >= 200:
        taxa = preco * 0.10
        return preco - taxa
    else:
        return preco
print(calcular_preço(200))  
print(calcular_preço(678))  
print(calcular_preço(789))  
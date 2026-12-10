preco = float(input("insira o preço: "))
porcentagem = float(input("insira sua porcentagem:"))

desconto = preco * (porcentagem / 100)
preco_final = preco - desconto
print("seu desconto é de:", desconto)
print("seu preço final é de: ", preco_final)
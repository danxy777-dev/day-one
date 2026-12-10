def classificar_status(stat):
    if stat >= 200 and stat <= 299:
        return "Sucesso"
    elif stat >= 300 and stat <= 399:
        return "Outro status"
    elif stat >= 400 and stat <= 499:
        return "Erro do cliente"
    else:
        return "Erro do servidor"
print(classificar_status(199))
print(classificar_status(404))
print(classificar_status(301))
print(classificar_status(600))
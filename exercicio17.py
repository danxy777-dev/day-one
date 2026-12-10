def validar_senha(senha):
    if len(senha) < 8:
        return False
    
    tem_numero = False
    for caractere in senha:
        if caractere.isdigit():
             tem_numero = True
    return tem_numero

print(validar_senha("ASd123b"))
print(validar_senha("ASd12323b"))
print(validar_senha("ASd14577b"))
print(validar_senha("ASdsd"))
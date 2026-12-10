def filtrar_ativos(usuarios):
    ativos = []
    for usuario in usuarios:
        if usuario.get("ativo") == True:
            ativos.append(usuario["nome"])
    return ativos

lista = [
    {"nome": "Ana", "ativo": True},
    {"nome": "João", "ativo": False},
    {"nome": "Carla", "ativo": True},
]

resultado = filtrar_ativos(lista)
print(resultado)  # ['Ana', 'Carla']

assert resultado == ["Ana", "Carla"]
assert filtrar_ativos([]) == []
print("Testes do exercício 30 aprovados!")

usuarios_teste = [
    {"nome": "Ana", "ativo": True},
    {"nome": "João", "ativo": False},
    {"nome": "Pedro"},               
    {"nome": "Carla", "ativo": True},
]
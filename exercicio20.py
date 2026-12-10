def contar_falhas(resultados):
    falhas = 0
    for resultado in resultados:
        if resultado.upper() == "FAIL":
            falhas += 1
    return falhas

print(contar_falhas(["PASS", "FAIL", "PASS", "FAIL"]))  
print(contar_falhas(["PASS", "PASS"]))                  
print(contar_falhas([]))                                
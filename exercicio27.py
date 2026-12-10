def resumir_testes(resultados):
    resumo = {"PASS": 0, "FAIL": 0}
    for item in resultados:
        status = item.upper()
        if status in resumo:
            resumo[status] += 1
    return resumo

print(resumir_testes(["PASS", "FAIL", "PASS", "fail"])) 
print(resumir_testes([]))                             
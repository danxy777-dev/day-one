status_codes = [200, 404, 200, 500, 201, 400, 200]
ok = 0
erro = 0
for codigo in status_codes:
 if codigo == 200:
  ok += 1
 else:
  erro += 1
print(f"Respostas 200: {ok} | Diferentes; {erro}")
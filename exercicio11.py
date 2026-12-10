texto = input("digite sua palavra ou frase: ").lower()
vogais = "aeiou"
total_vogais = 0
for letra in texto:
    if letra in vogais:
        total_vogais += 1
        print(f"Total de vogais: {total_vogais}")
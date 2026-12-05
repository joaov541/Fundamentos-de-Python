#3. Dada a lista [3, 8, 1, 9, 4, 7], crie uma nova lista só com os números maiores que 5 (dica: use for e if)

lista01 = [3, 8, 1, 9, 4, 7]
lista02 = []

for numero in lista01 :
    if numero > 5:
        lista02.append(numero)

print(lista02)
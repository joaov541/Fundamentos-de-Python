#24) Faça um programa que imprima na tela a tabuada de 1 a 10.

#Limpa tela no python
import os
os.system("cls" if os.name == "nt" else "clear")

print()
print()
print("|*******************************|")
print("|      tábuada do 1 ao 10       |")
print("|          VERSÃO 1.0           |")
print("|*******************************|")
print()
print()

for numero in range(1, 11):
    for i in range(1, 11):
        print(numero, "x", i, "=", numero * i)
    print("----------------")

print()
print("Fim do programa")
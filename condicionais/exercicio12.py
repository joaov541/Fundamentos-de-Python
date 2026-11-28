#12) Faça um programa que receba um número do usuário e informe se este número é
#par ou ímpar.

print()
print()
print("|*******************************|")
print("|         Par ou ímpar          |")
print("|          VERSÃO 1.0           |")
print("|*******************************|")
print()
print()

numero = int(input("Digite um número: "))

if numero % 2 == 0:
    print("O número é par.")
else:
    print("O número é ímpar.")
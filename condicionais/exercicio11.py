#11) Faça um programa que receba um número inteiro do usuário e informe se este
#número é positivo ou negativo.

print()
print()
print("|*******************************|")
print("|       Positivo ou Negativo    |")
print("|          VERSÃO 1.0           |")
print("|*******************************|")
print()
print()

numero = int(input("Digite um número: "))

if numero > 0:
    print("O número é positivo.")
else:
    if numero < 0:
        print("O número é negativo.")
    else:
        print("O número é zero.")
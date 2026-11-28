#23) Faça um programa que imprima na tela a tabuada de um número qualquer escolhido
#pelo usuário.

print()
print()
print("|*******************************|")
print("| tábuada do número rescolhido  |")
print("|          VERSÃO 1.0           |")
print("|*******************************|")
print()
print()

numero = int(input("Digite um número: "))

for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")

print()
print("Fim do programa")
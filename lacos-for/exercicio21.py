#21) Faça um programa que receba 15 números inteiros e imprima na tela
#a somatória dos 15 números.


print()
print()
print("|*******************************|")
print("|       Soma dos números        |")
print("|          VERSÃO 1.0           |")
print("|*******************************|")
print()
print()

total = 0

for i in range(15):
    n = int(input("Digite um número: "))
    total = total + n
    
print(f"Soma total: {total}")

print()
print("Fim do programa")
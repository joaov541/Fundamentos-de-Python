#22) Faça um programa que imprima os números ímpares de 0 a 50;

print()
print()
print("|*******************************|")
print("|     Números Ímpares/pares     |")
print("|          VERSÃO 1.1           |")
print("|*******************************|")
print()
print()

#for numero in range(1, 51, 2):
 #   print(numero)

for x in range(0, 51) :
    if x % 2 == 0:
        print(f"Número par: {x}")
    else:
        print(f"Número ímpar: {x}")
print()
print("Fim do programa")
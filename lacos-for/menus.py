import os
os.system("cls" if os.name == "nt" else "clear")

# criar um menu de opções
    # Escolha um opção:
    # 1) Soma
    # 2) Tabuada

print()
print()
print("|*******************************|")
print("|        Programa Menus         |")
print("|          VERSÃO 1.0           |")
print("|*******************************|")
print()
print()


# Desenha o menu
print("Escolha uma opção: ")
print("\t 1) Soma Total")
print("\t 2) Tabuada")

opcao = int(input("Opção: "))

if opcao == 1 :
    print("Você escolheu a opção 1")


    total = 0
    for i in range(1, 3):
        n = int(input("Digite um número: "))
        total = total + n
    
    print(f"Soma total: {total}")

else:
    print("Você escolheu a opção 2")

    print()

    for numero in range(1, 11):
        for i in range(1, 11):
            print(numero, "x", i, "=", numero * i)
        print("----------------")
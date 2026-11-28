#funções
def somar(n1, n2):
    return n1 + n2

def subtrair(n1, n2):
    return n1 - n2

def multiplicar(n1, n2):
    return n1 * n2

def difivir(n1, n2):
    if n2 == 0:
     print("Indefinido - divisão por zero")
    else:
     resultado = difivir(n1, n2)
    print(f"O resultado da subtração é: {resultado}")



opcao = -1

while opcao != 0:

    print("MENU CALCULADORA")
    print()
    print("\t1)Soma")
    print("\t2)Subtração")
    print("\t3)Multiplicação")
    print("\t4)Divisão")
    print("\t0)Sair")
    print()
        
    opcao = int(input("Digite uma opção:"))

    if opcao == 1:
        
        print("Você escolheu soma!")
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        resultado = somar(n1, n2)
        print(f"O resultado da soma é: {resultado}")

    elif opcao == 2:
        print("Você escolheu subtração!")
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        resultado = subtrair(n1, n2)
        print(f"O resultado da subtração é: {resultado}")

    elif opcao == 3:
        print("Você escolheu multiplicação!")
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        resultado = multiplicar(n1, n2)
        print(f"O resultado da multiplicação é: {resultado}")

    elif opcao == 4:
        print("Você escolheu divisão!")
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        resultado = difivir(n1, n2)
        print(resultado)

    elif opcao == 0:
        print("Obrigado por utilizar nossa calculadora!")
    else:
        print("Opção inválida")
        



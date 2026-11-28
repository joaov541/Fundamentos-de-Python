  #Colocar o menu aqui, com 4 opções onde a opção
   #1)Opção 1
   #2)Opção 2
   #3)Opção 3
   #4)Opção 4
   #5)Opção 5
   #0)Sair 0


opcao = -1
while opcao != 0:

    print("MENU OPÇÃO")
    print()
    print("\t1)Opção 1")
    print("\t2)Opção 2")
    print("\t3)Opção 3")
    print("\t4)opção 4")
    print("\t0)Sair")

    print()
    opcao = int(input("Digite uma opção:"))

    if opcao == 1:
        print("Escolheu a opção 1!")

    elif opcao == 2:
        print("Escolheu a opção 2!")

    elif opcao == 3:
        print("Escolheu a opção 3!")

    elif opcao == 4:
        print("Escolheu a opção 4!")
    elif opcao == 0:
        print("Obrigado por usar o nosso programa de escolhas, até mais!!")

    else:
        print("Opção inválida")



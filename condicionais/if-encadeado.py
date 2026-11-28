# Programa viagem ao parque

print()
print()
print("|*******************************|")
print("|   Programa Viagem ao parque   |")
print("|          VERSÃO 1.0           |")
print("|*******************************|")
print()
print()

#Dirigir o próprio veículo
# ir de uber

print("MENU:")
print("\t1) Carro próprio")
print("\t2) Uber")
print("\t3) Carona")
print("\t4) Moto")
print("\t5) Ônibus")

Opcao = int(input("Escolha uma opção: "))

if Opcao == 1:
    print("Você escolheu a opção 1, você irá dirigir")

elif Opcao == 2:
    print("Você escolheu a opção 2, você irá de uber")

elif Opcao == 3:
    print("Você escolheu a opção 3, você irá de Carona")

elif Opcao == 4:
    print("Você escolheu a opção 4, você irá de Moto")

elif Opcao == 5:
    print("Você escolheu a opção 5, você irá de Ônibus")

else:
    print("Opção inválida! Tente novamente")

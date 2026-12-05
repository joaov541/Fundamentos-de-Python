#2. Peça ao usuário 4 números, guarde numa lista e mostre a soma.

print("SOMA DOS QUATROS NÙMEROS")
print()

numeros = []

for i in range(4) :
    num = int(input("Digite um número: "))
    numeros.append(num)

print("A lista é: ", numeros)
print("A soma dos números é: ", sum(numeros))
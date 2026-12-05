

#nomes = ["João", "Isis", "Maria"]
#João = 0
#Isis = 1
#Maria = 2


# cada item da lista representa um índice

#------------MANIPULAÇÃO DE LISTAS-------------

#criar uma lista

frutas = ["maçã", "Banana", "tomate", "Laranja", "morango"]

print(frutas)
print(*frutas, sep = ", ")
print(f"A fruta do índice 2 é : {frutas[2]}")

#Adicionar um item no fim da lista
frutas.append("Pera")

#incluir um item em qualquer lugar da lista
frutas.insert(0, "Carambola")

#excluir um item da lista
frutas.remove("Banana")

#remove a fruta pelo índice
frutas.pop(2)

#sort -> ele prioriza as letras maiúsculas
frutas.sort(key=str.lower)

# quero imprimir a qtd de itens da minha lista
print(len(frutas))

#trabalhando com lista e laço

itens_compra = ["arvore de natal", "bolinhas", "pisca-pisca"]

print(itens_compra)

for item in itens_compra :
    print(item)
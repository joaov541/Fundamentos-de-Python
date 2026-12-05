#3. Crie uma agenda (dicionário) com 3 contatos (nome → telefone). Peça um nome ao usuário e mostre o telefone; se não existir, mostre "Contato não encontrado" (dica: use .get()).

contato1 = {"nome": "João", "telefone": "(11) 98765-4321"}
contato2 = {"nome": "Isis", "telefone": "(11) 91234-5678"}
contato3 = {"nome": "Maria", "telefone": "(11) 99876-5432"}

agenda = {
    contato1["nome"]: contato1,
    contato2["nome"]: contato2,
    contato3["nome"]: contato3
}


nome = input("Digite o nome do contato: ")

contato_encontrado = agenda.get(nome)

if contato_encontrado:
    print(contato_encontrado.get("telefone"))
else:
    print("Contato não encontrado")
#tupla é uma lista constante

tuplas = ()
data_nascimento = (5, 5, 2010)
print(data_nascimento)

#desempacota a tupla
dia, mes, ano = data_nascimento
print(f"O Pietro nasceu em: {dia}/{mes}/{ano}")

#--------------DCIONARIO---------
nomes = ["Brenda", "Thiago", "Kelvyn"]

aluna = {"nome": "Brenda", "idade": 25, "nota":10} #chave: valor
aluno = {"nome": "Thiago", "idade": 20, "nota":9.9} #chave: valor

#o get serve para consultar alguma iformação
print(aluno.get("idade"))
print(aluno.items())

for chave, valor in aluno.items():
    print(chave, "->" , valor)

alunos = [
    {"nome": "Brenda", "idade": 25, "nota":10},
    {"nome": "Thiago", "idade": 20, "nota":9.9},
    {"nome": "Kelvyn", "idade": 18, "nota":9.6},
    {"nome": "João", "idade": 18, "nota":10}

]#Lista de dicionarios

print()
for i in alunos:
    print(i["nome"], "tirou a nota: ", i["nota"])

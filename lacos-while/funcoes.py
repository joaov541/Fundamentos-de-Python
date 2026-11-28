
#Definição das funções
def saudacao():
   print("Olá")

#Crie uma função com o nome que você quiser que printe qualquer coisa
#logo em seguida você deverá chamar essa função
def minhaFuncao():
    print("Olá, meu nome é João e eu amo programação")

def imprimeNome(nome):
    print(f"Nome informado: {nome}")

def nomeCompleto(nome, sobrenome):
    print(f"Nome: {nome}")
    print(f"Sobrenome: {sobrenome}")
    print(f"Nome completo: {nome} {sobrenome}")

def dobro(n1):
    return f"O dobro é: {n1 * 2}"

    
#função com retorno
def devolveLivro(livro):
    return f"Devolução: {livro}"

#Códigos do programa
saudacao()
minhaFuncao()
imprimeNome("Isis")
imprimeNome("João")
nomeCompleto("João", "Nascimento")

resultadoDobro = dobro(2)
print(resultadoDobro)

devolucao = devolveLivro("Ação sob fogo")
print(devolucao)

import random


receitas = {
    "Macarronada" : ["macarrão", "molho de tomate", "queijo"],
    "Arroz de forno": ["arroz", "bacon", "queijo"],
    "Omelete": ["ovo", "lemom peper", "queijo"],
    "Tapioca": ["leite condensado", "coco ralado"],
    "Sopa de legumes": ["cenoura", "couve", "macarrão", "bacon"],
}

#Função 01: sortear os pratos conforme o número de dias
#criando a minha função
def sortear_cardapio(dias):
    #radom.sample -> sorteia sem repetir
    #list(receitas) -> pega apenas as chaves da "receitas"
    return random.sample(list(receitas), dias)

#função 2: pegar o cardapio gerado/sorteado e guardar em um arquivo txt
def salvar(cardapio):
    with open("semana.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write("CARDAPIO DA SEMANA\n")#\n -> pula pra linha de baixo

        for prato in cardapio:
            arquivo.write(f"Prato: {prato} \n")


try:
    dias_inseridos_pelo_usuario = int(input("Quantos dias vamos planejar? "))
    #usando minha função sortear cardapio
    cardapio = sortear_cardapio(dias_inseridos_pelo_usuario)

    salvar(cardapio)

except ValueError:
    print("xiii deu errado ein!!")
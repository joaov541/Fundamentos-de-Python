#2. Crie um dicionário de um produto (nome, preço, estoque). Aumente o preço em 10% e adicione a chave "categoria".

produto = {"nome": "Bola de basquete", "preco": 120.00, "estoque": 363}


produto["preco"] *= 1.10
produto["categoria"] = "esporte"

print(produto)

for chave, valor in produto.items():
    print(chave, "->" , valor)
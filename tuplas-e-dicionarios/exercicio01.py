#1. Crie uma tupla com as coordenadas (latitude, longitude) de uma cidade, desempacote em duas variáveis e mostre cada uma. Depois tente mudar um valor e explique o erro que aparece.


coordenadas = (-23.6229, -46.5548)

latitude, longitude = coordenadas

print(f"A latitude é: {latitude}")
print(f"A longitude é: {longitude}")

coordenadas[0] = -23.5505

#Esse erro acontece pois, a partir do momento em que cria uma tupla, não é possível alterar nenhuma informação, ela é imutável
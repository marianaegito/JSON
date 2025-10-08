print("--- Exercício 2 ---")

# Considere o arquivo “foods.txt”, com três colunas, no formato abaixo, onde cada linha representa um
# indivíduo com suas respectivas informações.
# NAME,ID,FAVORITEFOOD

import json
with open('foods.txt', 'r', encoding='utf-8') as jsonfoods:
    foods = {}
    for i in jsonfoods:
        separador = i.split(',')

        nome = separador.pop(0)
        id = separador.pop(0)
        favoritefood = separador.pop(0).strip() # Serve para tirar o /n

        foods[id] = {'nome': nome, 'foods': favoritefood}

with open('foods.json', 'w', encoding='utf-8') as jsonfoods:
    json.dump(foods, jsonfoods, indent=4, ensure_ascii=False)
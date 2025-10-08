print("--- Exercício 1 ---")

# Considere que o arquivo “notas.txt” apresenta uma listagem com os dados dos alunos de uma turma.
# Cada linha do arquivo apresenta os dados de um aluno, no formato:
# RM,NOME,NOTA1,NOTA2,NOTA3,NOTA4

import json

with open('notas.txt', 'r', encoding='utf-8') as jsonAlunos:
    alunos = {}
    for i in jsonAlunos:
        separador = i.split(',')

        rm = separador.pop(0)
        nome = separador.pop(0)
        listaNotas = [*separador]

        alunos[rm] = {'nome': nome, 'notas': listaNotas}

with open('notas.json', 'w', encoding='utf-8') as jsonAlunos:
    json.dump(alunos, jsonAlunos, indent=4, ensure_ascii=False)
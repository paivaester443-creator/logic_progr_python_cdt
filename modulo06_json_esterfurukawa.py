'''
Bloco de comentário

JavaScript Object Notation (Json) é um formato
leve de troca de dados, fácil para humanos
lerem e escreverem, e fácil para máquinas analisarem
e gerarem. Ele é baseado em um subconjunto
da linguagem de programação JavaScript,
mas é independente de linguagem, com muitos 
idiomas de programação incluindo código para gerar e
analisar Json.
'''

import json

with open('arquivo_leitura_em_json_esterfurukawa.json', 'r') as arquivo:
    dados_arquivo = json.load(arquivo)

dados_formatados = []

for item in dados_arquivo:
    aluno_formatado = {
        "Nome completo": item.get('nome') or item.get('Nome completo'),
        "Idade": item.get('Idade'),
        "CEP": item.get('cep') or item.get('CEP'),
        "ResgMatr": item.get('RestMatr') or item.get('RestMatr'),
        "E-Mail": item.get('email') or item.get('E-Mail')
    }
    dados_formatados.append(aluno_formatado)

with open('alunos_indicadores.json', 'w', enconding='utf-8') as novo_arquivo:
    json.dump(dados_formatados, novo_arquivo, ensure_ascii=False, indent=2)

print("Novo arquivo 'alunos_indicadores.json' criando com sucesso!")
arquivo_read = open('arquivo_leitura.txt', 'r', encoding='utf-8')

conteudo_arquivo = arquivo_read.readlines()

print(conteudo_arquivo[4].strip())

print(conteudo_arquivo[6].strip())

arquivo_read.close()
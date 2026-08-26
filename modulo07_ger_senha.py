'''

'''


import random
import string

def gerar_senha(tamanho):
    senha_caracteres = string.ascii_letters + string.punctuation + string.digits
    senha_gerada = ''.join(
        random.choice(senha_caracteres)for _ in range (tamanho)
        )
    return senha_gerada 
senha_usuario = gerar_senha(12)
print(f'Sua senha criada foi: {senha_usuario}')
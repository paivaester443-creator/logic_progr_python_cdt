'''

'''

import secrets
import string
import tkinter as tk
from tkinter import messagebox

# Definição das cores (usando códigos Hexadecimais para precisão)
COR_FUNDO = "#4169E1"    # Azul Royal (Royal Blue)
COR_BOTAO = "#F5FF3A"   # Amarelo Vagalume (um amarelo limão vibrante)
COR_TEXTO_BOTAO = "#000000" # Preto (para garantir leitura no botão)
COR_TEXTO_PADRAO = "#FFFFFF" # Branco (para os labels no fundo azul)

def ao_clicar_gerar():
    try:
        # Obtém o tamanho inserido pelo usuário
        tamanho = int(entry_tamanho.get())

        if tamanho <= 0:
            messagebox.showwarning(
                "Atenção", "Por favor, digite um número maior que zero!"
            )
            return

        # Conjunto de caracteres (letras, pontuação e dígitos)
        senha_caracteres = (
            string.ascii_letters + string.punctuation + string.digits
        )

        # Geração da senha de forma segura com a biblioteca secrets
        senha_gerada = "".join(
            secrets.choice(senha_caracteres) for _ in range(tamanho)
        )

        # Exibição do resultado na caixa de mensagem
        messagebox.showinfo(
            "Sucesso!", f"Sua senha criada foi:\n\n{senha_gerada}"
        )

    except ValueError:
        messagebox.showerror(
            "Erro", "Por favor, digite apenas números inteiros válidos!"
        )


# Configuração da Janela Principal
janela = tk.Tk()
janela.title("Criar Senhas -")
janela.geometry("400x325")
janela.config(padx=20, pady=20)

# Aplicando cor de fundo na janela
janela.config(bg=COR_FUNDO)

# Componentes da Interface (Labels, Entry e Button) com as cores aplicadas
label_instrucao = tk.Label(janela, text="Digite o tamanho da senha:", 
                           bg=COR_FUNDO, fg=COR_TEXTO_PADRAO)
label_instrucao.pack(pady=5)

entry_tamanho = tk.Entry(janela, width=10, justify="center")
entry_tamanho.insert(0, "12")
entry_tamanho.pack(pady=5)

# Botão com cor de fundo "Amarelo Vagalume" (bg=COR_BOTAO)
# 'activebackground' define a cor quando o botão é pressionado
botao_gerar = tk.Button(janela, text="Gerar Senha", command=ao_clicar_gerar,
                        bg=COR_BOTAO, fg=COR_TEXTO_BOTAO, 
                        font=("Arial", 10, "bold"),
                        activebackground="#D4DD1A") # Um amarelo ligeiramente mais escuro ao clicar
botao_gerar.pack(pady=15)

# Loop Principal
janela.mainloop()
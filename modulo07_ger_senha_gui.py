'''

'''


import random
import string
import tkinter as tk
from tkinter import messagebox


def ao_clicar_gerar():
    try:
        tamanho = int(entry_tamanho.get())

        if tamanho <= 0:
            messagebox.showwarning(
                "Atenção", "Por favor, digite um número maior que zero!"
            )
            return

        senha_caracteres = (
            string.ascii_letters + string.punctuation + string.digits
        )

        senha_gerada = "".join(
            random.choice(senha_caracteres) for _ in range(tamanho)
        )

        messagebox.showinfo(
            "Sucesso!", f"Sua senha criada foi:\n\n{senha_gerada}"
        )

    except ValueError:
        messagebox.showerror(
            "Erro", "Por favor, digite apenas números inteiros válidos!"
        )


janela = tk.Tk()
janela.title("Gerador de Senhas")
janela.geometry("300x180")
janela.config(padx=20, pady=20)

label_instrucao = tk.Label(janela, text="Digite o tamanho da senha:")
label_instrucao.pack(pady=5)

entry_tamanho = tk.Entry(janela, width=10, justify="center")
entry_tamanho.insert(0, "12")
entry_tamanho.pack(pady=5)

botao_gerar = tk.Button(janela, text="Gerar Senha", command=ao_clicar_gerar)
botao_gerar.pack(pady=15)

janela.mainloop()
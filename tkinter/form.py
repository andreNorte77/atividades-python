import tkinter as tk
from tkinter import messagebox

def enviar_dados():
    nome = entrada_nome.get()
    sobrenome = entrada_sobrenome.get()
    idade = entrada_idade.get()
    cpf = entrada_cpf.get()
    endereco = entrada_endereco.get()
    email = entrada_email.get()
    telefone = entrada_telefone.get()
    
    messagebox.showinfo("Sucesso!", f"Nome informado: {nome}\n "f"Sobrenome informado: {sobrenome}\n "f"Idade informado: {idade}\n "f"CPF informado: {cpf}\n "f"Endereço informado: {endereco}\n "f"Email informado: {email}\n" f"Telefone informado: {telefone}")

#criacao da janela
janela = tk.Tk()   
janela.title("Janela")
janela.geometry("400x300")

#etiqueta e entradas
titulo_nome = tk.Label(janela, text="Nome:", font=("Arial", 18))
titulo_nome.pack(anchor="w", pady=(5,2))

entrada_nome = tk.Entry(janela, width=30, font=("Arial", 18))
entrada_nome.pack(anchor="w", padx=(40))



titulo_sobrenome = tk.Label(janela, text="sobrenome:", font=("Arial", 18))
titulo_sobrenome.pack(anchor="w", pady=(5,2))

entrada_sobrenome = tk.Entry(janela, width=30, font=("Arial", 18))
entrada_sobrenome.pack(anchor="w", padx=(40))


titulo_idade = tk.Label(janela, text="idade:", font=("Arial", 18))
titulo_idade.pack(anchor="w", pady=(5,2))

entrada_idade = tk.Entry(janela, width=30, font=("Arial", 18))
entrada_idade.pack(anchor="w", padx=(40))


titulo_cpf = tk.Label(janela, text="CPF:", font=("Arial", 18))
titulo_cpf.pack(anchor="w", pady=(5,2))

entrada_cpf = tk.Entry(janela, width=30, font=("Arial", 18))
entrada_cpf.pack(anchor="w", padx=(40))


titulo_endereco = tk.Label(janela, text="Endereço:", font=("Arial", 18))
titulo_endereco.pack(anchor="w", pady=(5,2))

entrada_endereco = tk.Entry(janela, width=30, font=("Arial", 18))
entrada_endereco.pack(anchor="w", padx=(40))


titulo_email = tk.Label(janela, text="E-mail:", font=("Arial", 18))
titulo_email.pack(anchor="w", pady=(5,2))

entrada_email = tk.Entry(janela, width=30, font=("Arial", 18))
entrada_email.pack(anchor="w", padx=(40))


titulo_telefone = tk.Label(janela, text="Telefone:", font=("Arial", 18))
titulo_telefone.pack(anchor="w", pady=(5,2))

entrada_telefone = tk.Entry(janela, width=30, font=("Arial", 18))
entrada_telefone.pack(anchor="w", padx=(40))

botao = tk.Button(janela, text= "Salvar dados", font=("Arial", 18), command=enviar_dados)
botao.pack(side="bottom", padx=20)

janela.mainloop()
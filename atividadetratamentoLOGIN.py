import os

def limpa():
 os.system('cls' if os.name == 'nt' else 'clear')

try:
  dados = [{"usuario": "carlos", "senha": "38"}]
  limpa()
  print("Bem vindo a tela de login, forneça seu usuario e senha")
  usuario = input("Usuario:")
  senha = input("Senha:")
  credenciais_digitadas = {"usuario": usuario, "senha": senha}
except ValueError:
 limpa()
 print("\n[ERRO] usuario ou senha inválido!")
 input("Pressione ENTER para finalizar....")
  
finally:
 if credenciais_digitadas in dados:
  print("usuario correto!")
 else:
  print("usuario incorreto!")
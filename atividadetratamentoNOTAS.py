import os

def limpa():
 os.system('cls' if os.name == 'nt' else 'clear')

try:
 x = 0
 nota1 = int(input("Qual a nota do 1º (primeiro) trimestre?: "))

 nota2 = int(input("qual a nota do 2º (segundo) trimestre?: "))

 nota3 = int(input("qual a nota do 3º (terceiro) trimestre?: "))

 media = (nota1 + nota2 + nota3)/ 3

except ValueError:
 limpa()
 print("\n[ERRO] Você digitou uma nota inválida!")
 input("Pressione ENTER para finalizar....")


finally:
 limpa()
 print("Sua média foi:", media, "pontos!")
 
 input("Pressione ENTER para finalizar....")
 print("Operação finalizada com sucesso")
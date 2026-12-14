import os

def limpa():
 os.system('cls' if os.name == 'nt' else 'clear')

try:
 saldo = 100
 print("seu saldo é de", saldo)

 saque = int(input("Digite o valor do saque: "))

 if 0 < saque <= saldo:
    saldo = saldo - saque
    limpa()
    print("Saque realizado com sucesso!")
 else:
    print("Valor inválido ou saldo insuficiente!")
except ValueError:
 limpa()
 print("Voce nao tem o valor devido para fazer esse saque")
 input("Pressione ENTER para finalizar....")

finally:
 print("seu saldo é de", saldo)
 input("Pressione ENTER para finalizar....")
 print("Operação finalizada com sucesso")
import os
try: 
    print("Escolha o primeiro número:", end= " ")
    x = int(input())
    print("Escolha o segundo número:", end= " ")
    y = int(input())
    print(x / y)
except ZeroDivisionError:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Erro: Não é possível dividir um número por zero")
    print(input("Pressione ENTER para Continuar..."))
except ValueError:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Erro: Você precisa digitar um número inteiro válido!", "\n")
    print(input("Pressione ENTER para Continuar..."))
finally:
    print("Operação finalizada com sucesso")



    
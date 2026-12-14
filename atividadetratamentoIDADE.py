import os
try:
    print("qual é a sua idade?", end = " ")
    idade = int(input())
except ValueError:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Sua idade só pode ser número 😑")
    print(input("Pressione ENTER para Continuar..."))
finally:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Sua idade é de", idade , "anos")
    print(input("Pressione ENTER para Continuar..."))
    print("Operação finalizada com sucesso")



        
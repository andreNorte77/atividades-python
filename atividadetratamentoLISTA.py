import os
try: 
    nomes = ["Carlos", "João", "José", "Ronaldo", "Julia"]

    indice = int(input("Digite um número de 0 a 4: "))
    print(f"Nome escolhido: {nomes[indice]}")
except ValueError:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Indice pode ser letra agora é? 😑" "\n")
    print(input("Pressione ENTER para Continuar..."))
finally:
    print("Os nomes registrados foram: ", nomes)
    print(input("Pressione ENTER para Continuar..."))
    print("Operação finalizada com sucesso")   
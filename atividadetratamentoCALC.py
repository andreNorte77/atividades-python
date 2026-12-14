import os
try:
    num1 = float(input("Digite o primeiro número: "))
    operador = input("Digite a operação (+, -, *, /): ")
    num2 = float(input("Digite o segundo número: "))
    os.system('cls' if os.name == 'nt' else 'clear')
    

    if operador == '+':
        resultado = num1 + num2
    elif operador == '-':
        resultado = num1 - num2
    elif operador == '*':
        resultado = num1 * num2
    elif operador == '/':
        resultado = num1 / num2
    else:
        resultado = "Operador inválido."
    print(f"Resultado: {resultado}")
    input("Pressione ENTER para continuar...")
except ValueError:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("agora pode operar com letras? nao sou Albert Einstein não")
    input("Pressione ENTER para continuar...")
except ZeroDivisionError:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Erro: Não é possível dividir por zero.")
    input("Pressione ENTER para continuar...")
finally:
    print("Operação finalizada.")

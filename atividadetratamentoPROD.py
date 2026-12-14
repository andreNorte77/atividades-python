import os

def limpa():
 os.system('cls' if os.name == 'nt' else 'clear')

try:
 dados = [{"nome": "sabao", "quantidade": 10.0, "preco": 10.0}]
    
 produto = input("Insira o nome do produto: ")
 limpa()
    
 quantidade = float(input("Insira a quantidade: "))
 limpa()
    
 preco = float(input("Insira o preço: "))
 limpa()
    
 novo_produto = {"nome": produto, "quantidade": quantidade, "preco": preco}
 dados.append(novo_produto)

except ValueError:
 limpa()
 print("\n[ERRO] Você digitou um valor inválido!")

else:
 print("\n--- Resumo do Cadastro ---")
 print(f"Produto: {produto}")
 print(f"Quantidade: {quantidade}")
 print(f"Preço: R$ {preco}")

finally:
 print("\n--------------------------")
 input("Pressione ENTER para finalizar....")
 limpa()
 print("Processo de leitura finalizado.")

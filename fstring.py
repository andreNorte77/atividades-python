##Questão 1

##idade = input("Qual a sua idade? ")

##print(f"A sua idade é {idade} anos")

##Questão 2


##produto = input("Qual o nome do produto? ")
##preco = float(input("Qual o valor do produto? "))

##print(f"O nome do produto é {produto} e o valor dele é de R${preco: .2f}")

##Questão 3


##nome = input("Qual o nome do produto? ")
##preco = float(input("Qual o preco do produto? "))
##desconto = float(input("Qual o desconto do produto? "))

##desconto = preco * desconto /100
##final = preco - desconto
##print(f"O valor sem desconto é de R${preco: .2f} e o valor com desconto é de R${final: .2f}")

##Questão 4


##nome = input("Qual o nome do aluno? ")
##nota1 = float(input("Qual a 1ª nota do aluno? "))
##nota2 = float(input("Qual a 2ª nota do aluno? "))
##nota3 = float(input("Qual a 3ª nota do aluno? "))

##media = (nota1 + nota2 + nota3) / 3

##def ar(m):
## if media >= 7:
##    return 'Aprovado'
## else:
##    return 'Reprovado'

##print(f"Nota 1: {nota1: .2f}")
##print(f"Nota 2: {nota2: .2f}")
##print(f"Nota 3: {nota3: .2f}")
##print(f"Média Final: {media: .2f}")
##print(f"Situação: {ar(media)}")

##Questão 4



##nome_cliente = input("Digite o nome do cliente: ")
##nome_produto = input("Digite o nome do produto: ")
##quantidade_comprada = int(input("Digite a quantidade comprada: "))
##preco_un = float(input("Digite o preço unitário: "))

##total_compra = preco_un * quantidade_comprada

##print("==================================")
##print("         NOTA DA COMPRA           ")
##print("==================================")
##print(f"Cliente: {nome_cliente}          ")
##print(f"Produto: {nome_produto}          ")
##print(f"Quantidade: {quantidade_comprada}")
##print(f"Preço unitário: R${preco_un: .2f}       ")
##print(f"Total da compra: R${total_compra: .2f}  ")
##print("==================================")
##print("Obrigado pela preferência!        ")
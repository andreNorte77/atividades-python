##  Questão 1
##a = 20
##b = 6
##print(a + b)
##print(a - b)  
##print(a * b)
##print(a % b)
##print(a**b)
##print(a / b)

##  Questão 2

##numero = 10

##print( numero + 5)
##print(((numero + 5) * 2))
##print(((numero + 5) * 2) - 10)
##print((((numero + 5) * 2) - 10) / 5)

## Questão 3

##idade1 = 18
##idade2 = 25

##print("As idades são, idade 1: ", idade1, "e idade 2: ", idade2)

##if idade1 > idade2:
## print(idade1 , "é maior")
##else:
##  print(idade2 , "é maior")

##if idade1 < idade2:
## print(idade1 , "é menor")
##else:
##  print(idade2 , "é menor")

##if idade1 == idade2:
## print("é igual")
##else:
##  print("não é igual")

##if idade1 != idade2:
## print("é diferente")
##else:
##  print("não é diferente")

## Questão 4

##idade = 20
##tem_carteira = True

##if idade >= 18 and tem_carteira == True:
##    print("A pessoa tem +18 anos e possui carteira")
##else:
##    print("A pessoa tem -18 e nao possui carteira")


##if idade >= 18 or tem_carteira == True:
##    print("A pessoa tem +18 anos e possui carteira")
##else:
##    print("A pessoa nao tem nada")


##if not tem_carteira == False:
##    print("A pessoa possui carteira")
##else:
##    print("A pessoa não possui carteira")


## Questão 5 

##frutas = ["maçã", "banana", "laranja", "uva"]

##if "banana" in frutas:  
##    print("Banana está na lista")
##else:
##    print("Banana não está na lista")


##if "abacaxi" in frutas:  
##    print("Abacaxi está na lista")
##else:
##    print("Abacaxi não está na lista")

##if "uva" not in frutas:
##    print("Uva não está na lista")
##else:
##    print("Uva está na lista")

## Questão 6 

##a = 12
##b = 10

##print((a&b),"\n")

##resultado = a & b

##print(f"Resultado em decimal: {resultado}")

##print(f"{bin(a)} & {bin(b)} = {bin(resultado)} = ", resultado)


## Questão 7

##a = 12
##b = 10

##print(bin(a), "=", a)
##print(bin(b), "=", b)
##print((bin(a|b)), " = ", (a | b)) 

## Questão 8

##a = 5
##b = 2 

##print(bin(a), "=", a)
##print(bin(b), "=", b)
##print((bin(a^b)), " = ", (a ^ b)) 

##O operador XOR resulta em 1 apenas quando os bits comparados são diferentes.
##5 em binário: 0 1 0 1
##2 em binário: 0 0 1 0
##Resultado (XOR): 0 1 1 1
##Como os três últimos bits eram diferentes, todos viraram 1. O código binário 0111 equivale ao número 7 em decimal

## Questão 9

##numero = 8

##print(~numero)
##print(numero << 1)
##print(numero >> 1)

##print("Agora o número é 16: ")

##numero = 16

##print(~numero)
##print(numero << 1)
##print(numero >> 1) 

##Os operadores alteraram os valores originais da seguinte forma:
##<< 1 (Deslocamento à esquerda): Duplicou o valor original (8 virou 16; 16 virou 32).
##>> 1 (Deslocamento à direita): Cortou pela metade o valor original (8 virou 4; 16 virou 8).
##acontece porque o codigo moveu bits para a esquerda multiplicando o número por 2, e movendo para a direita o dividindo por 2.


## Questão 10

##Ler = 1
##Gravar = 2 
##Excluir = 4
##Administrar = 8

##permissoes_usuario = 7


##tem_leitura = (permissoes_usuario & 1) != 0
##print("Tem permissão de Ler:", tem_leitura)


##tem_gravacao = (permissoes_usuario & 2) != 0
##print("Tem permissão de Gravar:", tem_gravacao)


##tem_exclusao = (permissoes_usuario & 4) != 0
##print("Tem permissão de Excluir:", tem_exclusao)


##tem_admin = (permissoes_usuario & 8) != 0
##print("Tem permissão de Administrar:", tem_admin)

##Cada permissão ocupa uma posição de bit:
##1 em binário é 0001
##2 em binário é 0010
##4 em binário é 0100
##8 em binário é 1000
##Quando somamos 1 + 2 + 4, o resultado é 7.

##Em binário, o número 7 é representado como 0111. 

##Cada bit ativo 1 corresponde exatamente às permissões ativas:
##O primeiro bit (direita) vale 1 (Leitura)
##O segundo bit vale 2 (Gravação)
##O terceiro bit vale 4 (Exclusão)
##O quarto bit vale 8 (Administração), que está desligado (0) neste caso.
import mysql.connector
import os

conexao = mysql.connector.connect(
    host = "localhost",
    user  = "root",
    password = "",
    database = "prefeitura",
)

cursor = conexao.cursor()

def limpa():
    os.system('cls' if os.name == 'nt' else 'clear') 

def listar_bairros():
    limpa()
    comando_sql = "SELECT * FROM bairros"
    cursor.execute(comando_sql)
    bairros = cursor.fetchall()


    print("CÓDIGO    BAIRROS               ")
    print("--------------------------------")

    for id_bairro, nome_bairro in bairros:
     print(f"{id_bairro} \t {nome_bairro}")

    print("--------------------------------")
    input("\nPressione Enter para continuar...")
 

def buscar_moradores_bairro():
    limpa()
    idbairro = input("Digite o código do bairro: ")
    comando_sql = "SELECT moradores.nome, moradores.idade FROM moradores JOIN bairros ON moradores.id_bairro = bairros.id_bairro WHERE bairros.id_bairro = %s"
    cursor.execute(comando_sql, (idbairro,))
    procura = cursor.fetchall()

    if not procura: 
     print("Nenhum Morador Encontrado no Bairro Selecionado...")
    else: 
     print("\nMORADORES ENCONTRADOS:")
    for nome, idade in procura:  
     print(f"{nome} \t {idade} anos")
     input("\nPressione Enter para continuar...")

    
    
def listar_moradores():
    limpa()
    bairro_procurado = input("Digite o código do bairro : ")

    comando_sql = "SELECT moradores.nome, bairros.nome_bairro FROM moradores JOIN bairros ON moradores.id_bairro = bairros.id_bairro WHERE bairros.id_bairro = %s"
    cursor.execute(comando_sql, (bairro_procurado,))
    moradores = cursor.fetchall() 

    print("\nNome   \t\t  Bairro")
    print("--------------------------------")

    for nome, nome_bairro in moradores:
     print(f"{nome} \t  {nome_bairro}")

    print("--------------------------------")
    input("\nPressione Enter para continuar...")


try:
     while True: 
        limpa()
        print("SISTEMA DE CONSULTA DE MORADORES")
        print("--------------------------------")
        print("                                ")
        print(" 1. Listar Bairros              ")
        print(" 2. Buscar moradores por bairro ")
        print(" 3. Listar todos os moradores   ")
        print(" 4. Sair                        ")
        print("--------------------------------")
        opcao = int(input("Escolha uma opção: "))

        match opcao:
         case 1:
            listar_bairros()

         case 2:
            buscar_moradores_bairro()

         case 3:
            listar_moradores()

         case 4:
             limpa()
             print("\nSaindo do Sistema...")
             break
           
         case _:
             limpa()
             print("Opção Inválida... Tente novamente!")
             
             input("\nPressione Enter para continuar...")
             continue

except ValueError:
    limpa()
    print("Opção Inválida! Saindo do Sistema...\n")

import mysql.connector
import datetime

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="empresa"
)

cursor = mydb.cursor(dictionary=True)
mycursor = mydb.cursor()

def menu():
    print("\x1b[1J\x1b[1;1H")
    print("=================")
    print("1 - Cadastros")
    print("2 - Buscas")
    print("3 - Logout")
    print("=================")

def menu_cadastros():
    print("\x1b[1J\x1b[1;1H")
    print("=================")
    print("1 - Produtos")
    print("2 - Fornecedores")
    print("3 - Usuários")
    print("4 - Voltar")
    print("=================")

def verifica_tipo_usuario():
    while True:
        print("Tipo de Usuário: \n\t1. Administrador\n\t2. Atendente")
        opc = int(input("Opção: "))
        if opc == 1:
         return "Administrador"       
        elif opc == 2:
         return "Atendente"         
        else:
         print("Opção Inválida") 


while True:
    print("...Digite sair em Usuário ou Senha para encerrar...")
    print("===(LOGIN)===")
    usuario_login = input("Usuário: ")

    if usuario_login.lower() == "sair":
        break

    password = input("Senha: ")

    if password.lower() == "sair":
        break

    comando_sql = ("SELECT * FROM usuarios WHERE nome_usr = %s AND senha = %s")
    valores = (usuario_login, password)
    cursor.execute(comando_sql, valores)
    resultado = cursor.fetchone()

    if resultado:
        print("Login realizado com Sucesso")

        while True:
            menu()
            opcao = int(input("Opção: "))

            match opcao:
                case 1:
                    while True:
                        menu_cadastros()
                        opcao = int(input("Opção: "))

                        match opcao:
                            case 1:
                                print("\x1b[1J\x1b[1;1H")
                                print("===Cadastro de Produtos===\n")
                                descricao = input("Descrição: ")
                                data_cadastro = input("Data: ")
                                qtd_estoque = int(input("Quantidade Estoque: "))
                                valor_unit = float(input("Preço: "))

                                produto = {
                                    'descricao': descricao,
                                    'data_cadastro': data_cadastro,
                                    'qtd_estoque': qtd_estoque,
                                    'preco': valor_unit
                                }

                                while True:
                                    print("\n\n-----------------(Lista)------------------")
                                    print(f"1. Produto:  {produto['descricao']}")
                                    print(f"2. Data:  {produto['data_cadastro']}")
                                    print(f"3. Quantidade:  {produto['qtd_estoque']}")
                                    print(f"4. Preço:  {produto['preco']}")
                                    print("----------------------------------------------")
                                    op = input("E - Editar \nS - Salvar \nC - Cancelar\n")

                                    if (op == 'E') or (op == 'e'):
                                        alt = int(input("Informe o código: "))

                                        if alt == 1:
                                            produto['descricao'] = input("Descrição: ")

                                        elif alt == 2:
                                            produto['data_cadastro'] = input("Data de cadastro: ")

                                        elif alt == 3:
                                            produto['qtd_estoque'] = int(input("Quantidade: "))

                                        elif alt == 4:
                                            produto['preco'] = float(input("Preço: "))

                                        else:
                                            print("Opção Inválida")

                                    elif (op == 'S') or (op == 's'):
                                        print("\n\nSalvo com sucesso...")
                                        mycursor = mydb.cursor()
                                        data_atual = datetime.date.today()
                                        sql = "INSERT INTO produtos (descricao, data_cadastro, qtd_estoque, preco) VALUES (%s, %s, %s, %s)"
                                        val = (produto['descricao'], data_atual, produto['qtd_estoque'], produto['preco'])
                                        mycursor.execute(sql, val)
                                        mydb.commit()
                                        print(mycursor.rowcount, "Registro Inserido. ")
                                        input("Enter para continuar")
                                        break

                                    elif (op == 'C') or (op == 'c'):
                                        print("\nCadastro cancelado.")
                                        break

                            case 2: # cadastro de Fornecedores
                                print("\x1b[1J\x1b[1;1H")
                                print("===Cadastro de Fornecedores===\n")
                                nome_forn = input("Nome: ")
                                cnpj_forn = input("CNPJ: ")
                                telefone_forn = input("Telefone: ")
                                endereco_forn = input("Endereço: ")
                                email_forn = input("Email: ")

                                fornecedor = {
                                    'nome_forn': nome_forn,
                                    'cnpj_forn':cnpj_forn,
                                    'telefone_forn': telefone_forn,
                                    'endereco_forn': endereco_forn,
                                    'email_forn': email_forn
                                }

                                while True:
                                    print("\n\n-----------------(Lista Fornecedores)------------------")
                                    print(f"1. Nome:  {fornecedor['nome_forn']}")
                                    print(f"2. CNPJ:  {fornecedor['cnpj_forn']}")
                                    print(f"3. Telefone:  {fornecedor['telefone_forn']}")
                                    print(f"4. Endereço:  {fornecedor['endereco_forn']}")
                                    print(f"5. Email:  {fornecedor['email_forn']}")
                                    print("----------------------------------------------")
                                    op = input("E - Editar \nS - Salvar \nC - Cancelar\n")

                                    if (op == 'E') or (op == 'e'):
                                        alt = int(input("Informe o código: "))

                                        if alt == 1:
                                            fornecedor['nome_forn'] = input("Nome: ")

                                        elif alt == 2:
                                            fornecedor['cnpj_forn'] = input("CNPJ: ")

                                        elif alt == 3:
                                            fornecedor['telefone_forn'] = input("Telefone: ")

                                        elif alt == 4:
                                            fornecedor['endereco_forn'] = input("Endereço: ")

                                        elif alt == 5:
                                            fornecedor['email_forn'] = input("Email: ")

                                        else:
                                            print("Opção Inválida")

                                    elif (op == 'S') or (op == 's'):
                                        print("\n\nSalvo com sucesso...")
                                        mycursor = mydb.cursor()
                                        sql = "INSERT INTO fornecedor  (nome_forn, cnpj_forn, telefone_forn, endereco_forn, email_forn) VALUES (%s, %s, %s, %s, %s)"
                                        val = (fornecedor['nome_forn'], fornecedor['cnpj_forn'], fornecedor['telefone_forn'], fornecedor['endereco_forn'], fornecedor['email_forn'])
                                        mycursor.execute(sql, val)
                                        mydb.commit()
                                        print(mycursor.rowcount, "Registro Inserido. ")
                                        input("Enter para continuar")
                                        break

                                    elif (op == 'C') or (op == 'c'):
                                        print("\nCadastro cancelado.")
                                        break

                            case 3: # cadastro de Usuários
                                print("\x1b[1J\x1b[1;1H")
                                print("===Cadastro de Usuários===\n")
                                nome_completo = input("Nome: ")
                                nome_usr = input("Nome de usuario: ")
                                senha = input("Senha: ")
                                tipo_usuario = verifica_tipo_usuario()

                                usuarios = {
                                    'nome_completo': nome_completo,
                                    'nome_usr': nome_usr,
                                    'tipo_usuario':tipo_usuario,
                                    'senha': senha,
                                }

                                while True:
                                    print("\n\n-----------------(Lista Usuários)------------------")
                                    print(f"1. Nome:  {usuarios['nome_completo']}")
                                    print(f"2. Nome de Usuário:  {usuarios['nome_usr']}")
                                    print(f"3. Senha:  {usuarios['senha']}")
                                    print(f"4. Tipo de Usuário:  {usuarios['tipo_usuario']}")
                                    print("----------------------------------------------")
                                    op = input("E - Editar \nS - Salvar \nC - Cancelar\n")

                                    if (op == 'E') or (op == 'e'):
                                        alt = int(input("Informe o código: "))

                                        if alt == 1:
                                            usuarios['nome_completo'] = input("Nome: ")

                                        elif alt == 2:
                                            usuarios['nome_usr'] = input("Nome de Usuário: ")

                                        elif alt == 3:
                                            usuarios['senha'] = input("Senha: ")

                                        elif alt == 4:
                                           usuarios['tipo_usuario'] = verifica_tipo_usuario()
                                        
                                        else:
                                            print("Opção Inválida")

                                    elif (op == 'S') or (op == 's'):
                                        print("\n\nSalvo com sucesso...")
                                        mycursor = mydb.cursor()

                                        sql = """
                                            INSERT INTO usuarios
                                            (nome_completo, nome_usr, senha, tipo_usuario)
                                            VALUES (%s, %s, %s, %s)
                                        """

                                        val = (
                                            usuarios['nome_completo'],
                                            usuarios['nome_usr'],
                                            usuarios['senha'],
                                            usuarios['tipo_usuario']
                                        )

                                        mycursor.execute(sql, val)
                                        mydb.commit()
                                        print(mycursor.rowcount, "Registro Inserido.")
                                        input("Enter para continuar")
                                        break

                                    elif (op == 'C') or (op == 'c'):
                                        print("\nCadastro cancelado.")
                                        break

                            case 4:break

                            case _:
                                print("Opção inválida!")
                                input("Enter para continuar...")

                case 2:
                 print("\x1b[1J\x1b[1;1H")

                case 3:
                    print("Logout realizado!")
                    break

                case _:
                    print("Opção inválida!")
                    input("Enter para continuar...")

    else:
        print("Usuário ou senha inválidos!")
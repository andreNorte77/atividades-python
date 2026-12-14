import mysql.connector
from datetime import datetime

conexao = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "",
    database = "escola",
)


def salvar_registro(tabela: str, dados: dict):
    colunas = ", ".join(dados.keys())
    placeholders = ", ".join(["%s"] * len(dados))
    valores = tuple(dados.values())

    query = f"INSERT INTO {tabela} ({colunas}) VALUES ({placeholders})"

    cursor = conexao.cursor()
    cursor.execute(query, valores)
    conexao.commit()
    cursor.close()

    print(f"\nRegistro enviado com sucesso em {tabela}!")

def listar_registros(tabela:str):
    query =f"SELECT * FROM {tabela}"

    cursor = conexao.cursor()
    cursor.execute(query)
    registros = cursor.fetchall()

    for registro in registros:
        print(registro)

    cursor.close()

def alterar_registro(tabela: str, dados: dict, campo_id: str, valores_id):
    campos = ", ".join([f"{campos} = %s for campo in dados.keys()"])
    valores = tuple(dados.values()) + (valores_id,)

    query = f"UPDATE {tabela} SET {campos} WHERE {campo_id} = %s"

    cursor = conexao.cursor()
    cursor.execute(query, valores)
    conexao.commit()
    cursor.close()

    print(f"\nRegistro alterado com sucesso em {tabela}!")

def excluir_registro(tabela: str, campo_id: str, valor_id):
    query = f"DELETE FROM {tabela} WHERE {campo_id} = %s"

    cursor = conexao.cursor()
    cursor.execute(query, (valor_id,))
    conexao.commit()
    cursor.close()

    print(f"\nRegistro excluido com sucesso em {tabela}!")


def escolher_tabela():
    print("\nEscolha o tipo de registro:")
    print("1. Alunos")
    print("2. Clientes")
    print("3. Fornecedores")
    print("4. Produtos")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        return "alunos", "id_aluno"
    elif opcao == "2":
        return "cliente", "id_cliente"
    elif opcao == "3":
        return "fornecedores", "id_fornecedor"
    elif opcao == "4":
        return "produtos", "id_produto"
    else:
        print("\nOpção invalida.")

def cadastrar_cliente():
    dados_cliente ={
        "nome": input("Digite o nome do cliente: "),
        "email": input("Digite o email do cliente: "),
        "telefone": input("Digite o telefone do cliente: "),
    }
    salvar_registro("cliente", dados_cliente)
    input("\nCliente cadastrado com sucesso! Pressione Enter para continuar")


def cadastrar_fornecedor():
    dados_fornecedor ={
        "razao_social": input("Digite a razão social do fornecedor: "),
        "cnpj": input("Digite o CNPJ do fornecedor: "),
        "cidade": input("Digite a cidade do fornecedor: "),
    }
    salvar_registro("fornecedores", dados_fornecedor)
    input("\nFornecedor cadastrado com sucesso! Pressione Enter para continuar")


def cadastrar_produto():
    dados_produto ={
        "nome": input("Digite o nome do produto: "),
        "preco": input("Digite o preco do produto: "),
        "estoque": input("Digite o quantidade do produto: "),
    }
    salvar_registro("produtos", dados_produto)
    input("\nProduto cadastrado com sucesso! Pressione Enter para continuar")

def cadastrar_aluno():
    data_digitada = input("Digite a data de nascimento do aluno (DD/MM/YYYY): ")
    data_nascimento = datetime.strptime(data_digitada, "%d/%m/%Y").strftime("%Y-%m-%d")

    aluno_dados = {
        "nome": input("Digite o nome do aluno: "),
        "email": input("Digite o email do aluno: "),
        "telefone": input("Digite o telefone do aluno: "),
        "data_nascimento": data_nascimento,
        "cidade": input("Digite a cidade do aluno"),
        "status_aluno": input("Digite o status do aluno (ativo/inativo): "),
        "idade": int(input("Digite a idade do aluno: ")),
        "curso": input("Digite o curso do aluno: "),
    }

    salvar_registro("alunos", aluno_dados)
    input("\nAluno cadastrado com sucesso! Pressione Enter parar continuar...")

def listar_por_tipo():
    tabela, campo_id = escolher_tabela()

    if tabela:
        listar_registros(tabela)
        input("\nPressione Enter para continuar...")

def excluir_por_tipo():
    tabela, campo_id = escolher_tabela()

    if tabela:
        valor_id = int(input("Digite o ID que deseja exluir: "))
        excluir_registro(tabela, campo_id, valor_id)
        input("\nPressione Enter para continuar...")

def alterar_por_tipo(): 
    tabela, campo_id = escolher_tabela()

    if tabela:
        valor_id = int(input("Digite o ID que deseja alterar: "))
        campo = input("Digite o nome do campo que deseja alterar: ")
        novo_valor = input("Digite o novo valor: ")

        alterar_registro(tabela, {campo: novo_valor}, campo_id, valor_id)
        input("\nPressione Enter para continuar...")



while True:
    print("┌──────────────────────────────────────┐")
    print("│          MENU DE CADASTRO            │")
    print("├──────────────────────────────────────┤")
    print("│  [1] Cadastrar Aluno                 │")
    print("│  [2] Cadastrar Cliente               │")
    print("│  [3] Cadastrar Fornecedor            │")
    print("│  [4] Cadastrar Produto               │")
    print("├──────────────────────────────────────┤")
    print("│  [5] Listar Registros                │")
    print("│  [6] Alterar Registros               │")
    print("│  [7] Excluir Registros               │")
    print("├──────────────────────────────────────┤")
    print("│  [8] Sair                            │")
    print("└──────────────────────────────────────┘")

    opcao = input("Escolha uma opcao: ")

    if opcao == "1":
        cadastrar_aluno()
    elif opcao == "2":
        cadastrar_cliente()
    elif opcao == "3":
        cadastrar_fornecedor()
    elif opcao == "4":
        cadastrar_produto()
    elif opcao == "5":
        listar_por_tipo()
    elif opcao == "6":
        alterar_por_tipo()
    elif opcao == "7":
        excluir_por_tipo()
    elif opcao == "8":
        print("Saindo do sistema...")
        break
    else:
        input("\nOpcao invalida. Pressione Enter para continuar...")

conexao.close()
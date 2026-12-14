import mysql.connector
import os
from datetime import datetime
from tabulate import tabulate

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="escola",
)

def limpa():
    os.system('cls' if os.name == 'nt' else 'clear') 

while True:
    limpa()
    print("╔════════════════════════════════╗")
    print("║         SISTEMA ESCOLAR        ║")
    print("║                                ║")
    print("║       1. Cadastro              ║")
    print("║       2. Listar Alunos         ║")
    print("║       3. Buscar Alunos         ║")
    print("║       4. Alterar Aluno         ║")
    print("║       5. Excluir Aluno         ║")
    print("║       6. Sair                  ║")
    print("╚════════════════════════════════╝")
    opcoes = int(input("Escolha uma opção: "))

    match opcoes:
        case 1:
            limpa()
            nome = input("Digite o nome do aluno: ")
            idade = int(input("Digite a idade do aluno: "))
            data_digitada = input("Digite a data de nascimento do aluno (DD/MM/YYYY): ")
            data_nascimento = datetime.strptime(data_digitada, "%d/%m/%Y").strftime("%Y-%m-%d")
            email = input("Digite o email do aluno: ")
            telefone = input("Digite o telefone do aluno: ")
            cidade = input("Digite a cidade do aluno: ")
            curso = input("Digite o curso do aluno: ")
            status_aluno = input("Digite o status do aluno (ativo/inativo): ")
            bd = conexao.cursor()
            sql = "INSERT INTO alunos (nome, email, telefone, data_nascimento, cidade, status_aluno, idade, curso) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
            valores = (nome, email, telefone, data_nascimento, cidade, status_aluno, idade, curso)
            bd.execute(sql, valores)
            conexao.commit()
            input("\nAluno cadastrado com sucesso!")
        case 2:
            limpa()
            bd = conexao.cursor()
            sql = "SELECT * FROM alunos"
            bd.execute(sql)
            alunos = bd.fetchall()

            cabecalho = [coluna[0] for coluna in bd.description]
            print("\nLISTA DE ALUNOS\n")
            print(tabulate(alunos, headers=cabecalho, tablefmt="rounded_grid"))
            input("\nPressione Enter para continuar...")
        case 3:
            limpa()
            nome_busca = input("Digite o nome do aluno que deseja buscar: ").strip()
            bd = conexao.cursor()
            sql = "SELECT * FROM alunos WHERE nome LIKE %s"
            bd.execute(sql, (f"%{nome_busca}%",))
            alunos = bd.fetchall()

            if alunos:
                cabecalho = [coluna[0] for coluna in bd.description]
                print("\nALUNOS ENCONTRADOS\n")
                print(tabulate(alunos, headers=cabecalho, tablefmt="rounded_grid"))
            else:
                print("\nNenhum aluno encontrado.")

            input("\nPressione Enter para continuar...")
            pass
        case 4:
            limpa()
            bd = conexao.cursor()
            id_aluno = int(input("Digite o ID do aluno que deseja alterar: "))

            sql = "SELECT * FROM alunos WHERE id_aluno = %s"
            bd.execute(sql, (id_aluno,))
            aluno = bd.fetchone()

            if aluno:
                cabecalho = [coluna[0] for coluna in bd.description]
                print("\nDADOS DO ALUNO\n")
                print(tabulate([aluno], headers=cabecalho, tablefmt="rounded_grid"))

                print("\nO que deseja alterar?")
                print("1. Nome")
                print("2. Email")
                print("3. Telefone")
                print("4. Data de nascimento")
                print("5. Idade")
                print("6. Cidade")
                print("7. Curso")
                print("8. Status")
                print("9. Cancelar")
                opcao_alteracao = int(input("Escolha uma opção: "))

                match opcao_alteracao:
                    case 1:
                        campo = "nome"
                        novo_valor = input("Digite o novo nome: ")
                    case 2:
                        campo = "email"
                        novo_valor = input("Digite o novo email: ")
                    case 3:
                        campo = "telefone"
                        novo_valor = input("Digite o novo telefone: ")
                    case 4:
                        campo = "data_nascimento"
                        data_digitada = input("Digite a nova data de nascimento (DD/MM/YYYY): ")
                        novo_valor = datetime.strptime(data_digitada, "%d/%m/%Y").strftime("%Y-%m-%d")
                    case 5:
                        campo = "idade"
                        novo_valor = int(input("Digite a nova idade: "))
                    case 6:
                        campo = "cidade"
                        novo_valor = input("Digite a nova cidade: ")
                    case 7:
                        campo = "curso"
                        novo_valor = input("Digite o novo curso: ")
                    case 8:
                        campo = "status_aluno"
                        novo_valor = input("Digite o novo status do aluno (ativo/inativo): ")
                    case 9:
                        input("\nAlteração cancelada.")
                        continue
                    case _:
                        input("\nOpção inválida.")
                        continue

                sql = f"UPDATE alunos SET {campo} = %s WHERE id_aluno = %s"
                bd.execute(sql, (novo_valor, id_aluno))
                conexao.commit()
                input("\nAluno alterado com sucesso!")
            else:
                input("\nAluno não encontrado.")
        case 5:
            pass
        case 6:
            print("Saindo do sistema...")
            break
        case _:
            print("Opção inválida. Tente novamente.")

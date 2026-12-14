import mysql.connector

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database=""
)
cursor = conexao.cursor()

while True:
    opcao = input("1 Cadastrar 2 Login 3 Listar 4 Excluir 5 Atualizar 6 Sair: ")

    if opcao == "1":
        nome = input("Nome: ")
        senha = input("Senha: ")
        email = input("Email: ")
        cursor.execute("INSERT INTO usuario (nome,senha,email) VALUES (%s,%s,%s)", (nome, senha, email))
        conexao.commit()

    elif opcao == "2":
        cursor.execute("SELECT * FROM usuario WHERE email=%s AND senha=%s", (input("Email: "), input("Senha: ")))
        print(cursor.fetchone())

    elif opcao == "3":
        cursor.execute("SELECT * FROM usuario")
        print(cursor.fetchall())

    elif opcao == "4":
        cursor.execute("DELETE FROM usuario WHERE id=%s", (input("ID: "),))
        conexao.commit()

    elif opcao == "5":
        cursor.execute("UPDATE usuario SET nome=%s WHERE id=%s", (input("Novo nome: "), input("ID: ")))
        conexao.commit()

    elif opcao == "6":
        break

cursor.close()
conexao.close()

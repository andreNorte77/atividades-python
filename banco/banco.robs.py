import hashlib, secrets
import mysql.connector

class BancoDados:
    def conectar(self):
        self.conexao = mysql.connector.connect(host="localhost", user="root", password="", database="banco_python")
        self.cursor = self.conexao.cursor()

    def executar(self, sql, valores=()):
        self.cursor.execute(sql, valores)
        return self.cursor

    def consultar(self, sql, valores=()):
        self.cursor.execute(sql, valores)
        return self.cursor.fetchall()

    def fechar(self):
        self.cursor.close()
        self.conexao.close()


def criar_hash(senha):
    salt = secrets.token_hex(8)
    senha_hash = hashlib.pbkdf2_hmac("sha256", senha.encode(), salt.encode(), 50000).hex()
    return salt + "$" + senha_hash

def conferir_senha(senha, senha_salva):
    try:
        salt, hash_salvo = senha_salva.split("$")
        novo_hash = hashlib.pbkdf2_hmac("sha256", senha.encode(), salt.encode(), 50000).hex()
        return novo_hash == hash_salvo
    except:
        return False


class Usuario:
    def __init__(self, banco, id_usuario, login, perfil):
        self.banco = banco
        self.id_usuario = id_usuario
        self.login = login
        self.perfil = perfil

    @staticmethod
    def autenticar(banco, login, senha):
        banco.executar("SELECT id_usuario,login,senha_hash,perfil,ativo FROM usuarios WHERE login=%s", (login,))
        usuario = banco.cursor.fetchone()
        if usuario and usuario[4] and conferir_senha(senha, usuario[2]):
            return usuario
        return None


class ContaBancaria:
    def __init__(self, banco, id_conta, numero_conta):
        self.banco = banco
        self.id_conta = id_conta
        self.numero_conta = numero_conta

    def exibir_saldo(self):
        self.banco.executar("SELECT saldo,status FROM contas WHERE id_conta=%s", (self.id_conta,))
        conta = self.banco.cursor.fetchone()
        if conta:
            print(f"Saldo: R$ {float(conta[0]):.2f} | Status: {conta[1]}")

    def depositar(self, valor):
        if valor <= 0:
            print("Valor inválido.")
            return
        try:
            self.banco.conexao.start_transaction()
            self.banco.executar("SELECT status FROM contas WHERE id_conta=%s FOR UPDATE", (self.id_conta,))
            conta = self.banco.cursor.fetchone()
            if not conta or conta[0] != "ATIVA":
                self.banco.conexao.rollback()
                print("Conta bloqueada.")
                return
            self.banco.executar("UPDATE contas SET saldo=saldo+%s WHERE id_conta=%s", (valor, self.id_conta))
            self.banco.executar(
                "INSERT INTO movimentacoes (id_conta,tipo,valor,descricao) VALUES (%s,'DEPOSITO',%s,'Depósito realizado')",
                (self.id_conta, valor)
            )
            self.banco.conexao.commit()
            print("Depósito realizado.")
        except mysql.connector.Error as erro:
            self.banco.conexao.rollback()
            print("Erro:", erro)

    def sacar(self, valor):
        if valor <= 0:
            print("Valor inválido.")
            return
        try:
            self.banco.conexao.start_transaction()
            self.banco.executar("SELECT saldo,status FROM contas WHERE id_conta=%s FOR UPDATE", (self.id_conta,))
            conta = self.banco.cursor.fetchone()
            if not conta or conta[1] != "ATIVA":
                self.banco.conexao.rollback()
                print("Conta bloqueada.")
                return
            if valor > float(conta[0]):
                self.banco.conexao.rollback()
                print("Saldo insuficiente.")
                return
            self.banco.executar("UPDATE contas SET saldo=saldo-%s WHERE id_conta=%s", (valor, self.id_conta))
            self.banco.executar(
                "INSERT INTO movimentacoes (id_conta,tipo,valor,descricao) VALUES (%s,'SAQUE',%s,'Saque realizado')",
                (self.id_conta, valor)
            )
            self.banco.conexao.commit()
            print("Saque realizado.")
        except mysql.connector.Error as erro:
            self.banco.conexao.rollback()
            print("Erro:", erro)

    def transferir(self, numero_destino, valor):
        if valor <= 0:
            print("Valor inválido.")
            return
        try:
            self.banco.conexao.start_transaction()
            self.banco.executar("SELECT saldo,status FROM contas WHERE id_conta=%s FOR UPDATE", (self.id_conta,))
            origem = self.banco.cursor.fetchone()
            self.banco.executar("SELECT id_conta,status FROM contas WHERE numero_conta=%s FOR UPDATE", (numero_destino,))
            destino = self.banco.cursor.fetchone()

            if not origem or origem[1] != "ATIVA":
                self.banco.conexao.rollback()
                print("Conta de origem bloqueada.")
                return
            if not destino or destino[1] != "ATIVA":
                self.banco.conexao.rollback()
                print("Conta de destino inválida ou bloqueada.")
                return
            if destino[0] == self.id_conta:
                self.banco.conexao.rollback()
                print("Não transfira para a mesma conta.")
                return
            if valor > float(origem[0]):
                self.banco.conexao.rollback()
                print("Saldo insuficiente.")
                return

            codigo = secrets.randbelow(900000) + 100000
            self.banco.executar("UPDATE contas SET saldo=saldo-%s WHERE id_conta=%s", (valor, self.id_conta))
            self.banco.executar("UPDATE contas SET saldo=saldo+%s WHERE id_conta=%s", (valor, destino[0]))
            self.banco.executar(
                "INSERT INTO movimentacoes (id_conta,tipo,valor,descricao,id_transferencia) VALUES (%s,'TRANSFERENCIA_ENVIADA',%s,%s,%s)",
                (self.id_conta, valor, "Enviada para " + numero_destino, codigo)
            )
            self.banco.executar(
                "INSERT INTO movimentacoes (id_conta,tipo,valor,descricao,id_transferencia) VALUES (%s,'TRANSFERENCIA_RECEBIDA',%s,%s,%s)",
                (destino[0], valor, "Recebida da conta " + self.numero_conta, codigo)
            )
            self.banco.conexao.commit()
            print("Transferência realizada.")
        except mysql.connector.Error as erro:
            self.banco.conexao.rollback()
            print("Erro:", erro)


class Gerente(Usuario):
    def permitido(self):
        if self.perfil != "GERENTE":
            print("Acesso negado.")
            return False
        return True

    def cadastrar_cliente(self):
        if not self.permitido():
            return
        nome = input("Nome: ").strip()
        cpf = input("CPF: ").strip()
        telefone = input("Telefone: ").strip()
        email = input("E-mail: ").strip()
        login = input("Login: ").strip()
        senha = input("Senha: ").strip()

        if not nome or not cpf or not login or not senha:
            print("Preencha os campos obrigatórios.")
            return
        try:
            self.banco.conexao.start_transaction()
            self.banco.executar(
                "INSERT INTO usuarios (login,senha_hash,perfil,ativo) VALUES (%s,%s,'CLIENTE',TRUE)",
                (login, criar_hash(senha))
            )
            id_usuario = self.banco.cursor.lastrowid
            self.banco.executar(
                "INSERT INTO clientes (id_usuario,nome,cpf,telefone,email) VALUES (%s,%s,%s,%s,%s)",
                (id_usuario, nome, cpf, telefone, email)
            )
            self.banco.conexao.commit()
            print("Cliente cadastrado.")
        except mysql.connector.Error as erro:
            self.banco.conexao.rollback()
            print("Erro:", erro)

    def listar_clientes(self):
        if not self.permitido():
            return
        clientes = self.banco.consultar("SELECT id_cliente,nome,cpf,telefone,email FROM clientes")
        if not clientes:
            print("Nenhum cliente.")
            return
        for c in clientes:
            print(f"ID:{c[0]} | {c[1]} | CPF:{c[2]} | Tel:{c[3]} | {c[4]}")

    def buscar_cliente(self):
        if not self.permitido():
            return
        cpf = input("CPF: ").strip()
        self.banco.executar("SELECT id_cliente,nome,cpf,telefone,email FROM clientes WHERE cpf=%s", (cpf,))
        c = self.banco.cursor.fetchone()
        print(c if c else "Cliente não encontrado.")

    def alterar_cliente(self):
        if not self.permitido():
            return
        cpf = input("CPF: ").strip()
        self.banco.executar("SELECT id_cliente FROM clientes WHERE cpf=%s", (cpf,))
        cliente = self.banco.cursor.fetchone()
        if not cliente:
            print("Cliente não encontrado.")
            return

        print("[1] Nome [2] CPF [3] Telefone [4] E-mail")
        opcao = input("Campo: ").strip()
        campos = {"1":"nome", "2":"cpf", "3":"telefone", "4":"email"}
        if opcao not in campos:
            print("Opção inválida.")
            return

        novo = input("Novo valor: ").strip()
        self.banco.executar(f"UPDATE clientes SET {campos[opcao]}=%s WHERE id_cliente=%s", (novo, cliente[0]))
        self.banco.conexao.commit()
        print("Dados alterados.")

    def abrir_conta(self):
        if not self.permitido():
            return
        cpf = input("CPF: ").strip()
        self.banco.executar("SELECT id_cliente FROM clientes WHERE cpf=%s", (cpf,))
        cliente = self.banco.cursor.fetchone()
        if not cliente:
            print("Cliente não encontrado.")
            return

        numero = str(secrets.randbelow(900000) + 100000)
        try:
            self.banco.executar(
                "INSERT INTO contas (id_cliente,numero_conta,saldo,status) VALUES (%s,%s,0,'ATIVA')",
                (cliente[0], numero)
            )
            self.banco.conexao.commit()
            print("Conta criada:", numero)
        except mysql.connector.Error as erro:
            self.banco.conexao.rollback()
            print("Erro:", erro)

    def listar_contas(self):
        if not self.permitido():
            return
        contas = self.banco.consultar(
            "SELECT co.numero_conta,cl.nome,co.saldo,co.status FROM contas co "
            "JOIN clientes cl ON co.id_cliente=cl.id_cliente"
        )
        if not contas:
            print("Nenhuma conta.")
            return
        for c in contas:
            print(f"Conta:{c[0]} | {c[1]} | R${float(c[2]):.2f} | {c[3]}")

    def bloquear_conta(self):
        if not self.permitido():
            return
        numero = input("Conta: ").strip()
        self.banco.executar("SELECT id_conta,status FROM contas WHERE numero_conta=%s", (numero,))
        conta = self.banco.cursor.fetchone()
        if not conta:
            print("Conta não encontrada.")
            return
        status = "BLOQUEADA" if conta[1] == "ATIVA" else "ATIVA"
        self.banco.executar("UPDATE contas SET status=%s WHERE id_conta=%s", (status, conta[0]))
        self.banco.conexao.commit()
        print("Status:", status)

    def consultar_movimentacoes(self):
        if not self.permitido():
            return
        numero = input("Conta: ").strip()
        self.banco.executar("SELECT id_conta FROM contas WHERE numero_conta=%s", (numero,))
        conta = self.banco.cursor.fetchone()
        if not conta:
            print("Conta não encontrada.")
            return

        movs = self.banco.consultar(
            "SELECT tipo,valor,data_movimentacao,descricao FROM movimentacoes "
            "WHERE id_conta=%s ORDER BY data_movimentacao DESC",
            (conta[0],)
        )
        if not movs:
            print("Nenhuma movimentação.")
            return
        for m in movs:
            print(f"{m[2]} | {m[0]} | R${float(m[1]):.2f} | {m[3]}")


class Cliente(Usuario):
    def __init__(self, banco, id_usuario, login, perfil):
        super().__init__(banco, id_usuario, login, perfil)
        banco.executar("SELECT id_cliente,nome FROM clientes WHERE id_usuario=%s", (id_usuario,))
        dados = banco.cursor.fetchone()
        self.id_cliente = dados[0]
        self.nome = dados[1]

    def buscar_conta(self):
        self.banco.executar(
            "SELECT id_conta,numero_conta FROM contas WHERE id_cliente=%s LIMIT 1",
            (self.id_cliente,)
        )
        conta = self.banco.cursor.fetchone()
        if not conta:
            print("Você não possui conta.")
            return None
        return ContaBancaria(self.banco, conta[0], conta[1])

    def consultar_saldo(self):
        conta = self.buscar_conta()
        if conta:
            conta.exibir_saldo()

    def depositar(self):
        conta = self.buscar_conta()
        if conta:
            try:
                conta.depositar(float(input("Valor: R$ ").replace(",", ".")))
            except ValueError:
                print("Valor inválido.")

    def sacar(self):
        conta = self.buscar_conta()
        if conta:
            try:
                conta.sacar(float(input("Valor: R$ ").replace(",", ".")))
            except ValueError:
                print("Valor inválido.")

    def transferir(self):
        conta = self.buscar_conta()
        if conta:
            try:
                destino = input("Conta destino: ").strip()
                valor = float(input("Valor: R$ ").replace(",", "."))
                conta.transferir(destino, valor)
            except ValueError:
                print("Valor inválido.")

    def consultar_extrato(self):
        conta = self.buscar_conta()
        if not conta:
            return
        movs = self.banco.consultar(
            "SELECT tipo,valor,data_movimentacao,descricao FROM movimentacoes "
            "WHERE id_conta=%s ORDER BY data_movimentacao DESC",
            (conta.id_conta,)
        )
        if not movs:
            print("Nenhuma movimentação.")
            return
        for m in movs:
            print(f"{m[2]} | {m[0]} | R${float(m[1]):.2f} | {m[3]}")

    def meus_dados(self):
        self.banco.executar(
            "SELECT nome,cpf,telefone,email FROM clientes WHERE id_cliente=%s",
            (self.id_cliente,)
        )
        d = self.banco.cursor.fetchone()
        print(f"Nome: {d[0]} | CPF: {d[1]} | Telefone: {d[2]} | E-mail: {d[3]}")


class SistemaBancario:
    def __init__(self):
        self.banco = BancoDados()

    def criar_gerente(self):
        self.banco.executar("SELECT id_usuario FROM usuarios WHERE perfil='GERENTE' LIMIT 1")
        if not self.banco.cursor.fetchone():
            print("Crie o primeiro gerente.")
            login = input("Login: ").strip()
            senha = input("Senha: ").strip()
            self.banco.executar(
                "INSERT INTO usuarios (login,senha_hash,perfil,ativo) VALUES (%s,%s,'GERENTE',TRUE)",
                (login, criar_hash(senha))
            )
            self.banco.conexao.commit()

    def menu_gerente(self, g):
        while True:
            print("\n1-Cadastrar 2-Listar clientes 3-Buscar 4-Alterar")
            print("5-Abrir conta 6-Listar contas 7-Bloquear/Desbloquear")
            print("8-Movimentações 9-Sair")
            op = input("Opção: ").strip()

            if op == "1": g.cadastrar_cliente()
            elif op == "2": g.listar_clientes()
            elif op == "3": g.buscar_cliente()
            elif op == "4": g.alterar_cliente()
            elif op == "5": g.abrir_conta()
            elif op == "6": g.listar_contas()
            elif op == "7": g.bloquear_conta()
            elif op == "8": g.consultar_movimentacoes()
            elif op == "9": break
            else: print("Opção inválida.")

    def menu_cliente(self, c):
        while True:
            print(f"\nBem-vindo, {c.nome}")
            print("1-Saldo 2-Depósito 3-Saque 4-Transferência 5-Extrato 6-Meus dados 7-Sair")
            op = input("Opção: ").strip()

            if op == "1": c.consultar_saldo()
            elif op == "2": c.depositar()
            elif op == "3": c.sacar()
            elif op == "4": c.transferir()
            elif op == "5": c.consultar_extrato()
            elif op == "6": c.meus_dados()
            elif op == "7": break
            else: print("Opção inválida.")

    def login(self):
        while True:
            print("\n===== BANCO PYTHON =====")
            print("[1] Entrar  [0] Sair")
            op = input("Opção: ").strip()

            if op == "0":
                break
            if op != "1":
                print("Opção inválida.")
                continue

            login = input("Login: ").strip()
            senha = input("Senha: ").strip()
            usuario = Usuario.autenticar(self.banco, login, senha)

            if not usuario:
                print("Login ou senha inválidos.")
                continue

            if usuario[3] == "GERENTE":
                self.menu_gerente(Gerente(self.banco, usuario[0], usuario[1], usuario[3]))
            else:
                self.menu_cliente(Cliente(self.banco, usuario[0], usuario[1], usuario[3]))

    def executar(self):
        try:
            self.banco.conectar()
            self.criar_gerente()
            self.login()
        except mysql.connector.Error as erro:
            print("Erro no banco:", erro)
        finally:
            if hasattr(self.banco, "conexao"):
                self.banco.fechar()


if __name__ == "__main__":
    SistemaBancario().executar()

class ContaBancaria:
    """Representa uma conta bancária simples."""

    def __init__(self, titular, saldo=0.0):
        self.titular = titular
        self.saldo = float(saldo)

    def depositar(self, valor):
        if valor <= 0:
            print("O depósito não foi realizado: informe um valor maior que zero.")
            return False

        self.saldo += valor
        print(f"Depósito de R$ {valor:.2f} realizado com sucesso.")
        return True

    def exibir_saldo(self):
        print(f"Saldo de {self.titular}: R$ {self.saldo:.2f}")
        return self.saldo

    def sacar(self, valor):
        if valor <= 0:
            print("O saque não foi realizado: informe um valor maior que zero.")
            return False
        if valor > self.saldo:
            print("O saque não foi realizado: saldo insuficiente.")
            return False

        self.saldo -= valor
        print(f"Saque de R$ {valor:.2f} realizado com sucesso.")
        return True


def ler_valor(prompt):
    try:
        return float(input(prompt).replace(",", "."))
    except ValueError:
        print("Valor inválido. Digite um número.")
        return None


def main():
    titular = input("Nome do titular: ").strip() or "Cliente"
    conta = ContaBancaria(titular)

    while True:
        print("\n1 - Depositar\n2 - Consultar saldo\n3 - Sacar\n0 - Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            valor = ler_valor("Valor do depósito: R$ ")
            if valor is not None:
                conta.depositar(valor)
        elif opcao == "2":
            conta.exibir_saldo()
        elif opcao == "3":
            valor = ler_valor("Valor do saque: R$ ")
            if valor is not None:
                conta.sacar(valor)
        elif opcao == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
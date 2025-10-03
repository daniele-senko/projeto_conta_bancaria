from cliente import Cliente
from conta_corrente import ContaCorrente
from conta_poupanca import ContaPoupanca


# Banco gerencia clientes e contas
# Pergunta: "Como organizar relacionamento cliente-conta?"
# Resposta: Banco cria clientes e contas; cada conta é vinculada a um cliente
class Banco:
    def __init__(self, nome):
        self.nome = nome
        self.clientes = []
        self.contas = []

    # criar cliente
    def criar_cliente(self, nome, cpf):
        cliente = Cliente(nome, cpf)
        self.clientes.append(cliente)
        return cliente

    # buscar cliente por CPF
    def buscar_cliente_por_cpf(self, cpf):
        for c in self.clientes:
            if c.cpf == cpf:
                return c
        return None

    # criar conta corrente
    def criar_conta_corrente(self, cpf, saldo_inicial=0, limite=0, taxa_saque=0):
        cliente = self.buscar_cliente_por_cpf(cpf)
        if not cliente:
            print("Cliente não encontrado!")
            return None
        conta = ContaCorrente(cliente, saldo_inicial, limite, taxa_saque)
        cliente.adicionar_conta(conta)
        self.contas.append(conta)
        return conta

    # criar conta poupança
    def criar_conta_poupanca(self, cpf, saldo_inicial=0):
        cliente = self.buscar_cliente_por_cpf(cpf)
        if not cliente:
            print("Cliente não encontrado!")
            return None
        conta = ContaPoupanca(cliente, saldo_inicial)
        cliente.adicionar_conta(conta)
        self.contas.append(conta)
        return conta

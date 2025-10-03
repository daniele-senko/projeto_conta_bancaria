# Classe Cliente
# Pergunta: "Como representar clientes e suas contas?"
# Resposta: Cada cliente é um objeto com nome, CPF e lista de contas.
class Cliente:
    def __init__(self, nome, cpf):
        self.__nome = nome  # encapsulamento: impede alteração direta do nome
        self.__cpf = cpf  # encapsulamento do CPF
        self.__contas = []  # lista de contas do cliente

    # propriedade para ler nome
    # Pergunta: "Como proteger dados importantes do cliente?"
    # Resposta: Usamos @property para permitir leitura sem alteração direta
    @property
    def nome(self):
        return self.__nome

    # propriedade para ler CPF
    @property
    def cpf(self):
        return self.__cpf

    # adiciona uma conta ao cliente
    # Pergunta: "Como garantir que cada conta está vinculada corretamente ao cliente?"
    # Resposta: Validamos se a conta pertence a este cliente antes de adicionar
    def adicionar_conta(self, conta):
        if conta.cliente != self:
            raise ValueError("Conta não pertence a este cliente.")
        self.__contas.append(conta)

    # retorna lista de contas (cópia para não expor lista privada)
    @property
    def contas(self):
        return list(self.__contas)

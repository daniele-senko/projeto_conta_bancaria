from conta import Conta


# ContaCorrente herda de Conta (herança)
# Pergunta: "Como reutilizar código sem duplicar?"
# Resposta: Herança permite usar atributos e métodos da classe base.
class ContaCorrente(Conta):
    def __init__(self, cliente, saldo_inicial=0, limite=0, taxa_saque=0):
        super().__init__(cliente, saldo_inicial)
        self.limite = limite  # limite de crédito
        self.taxa_saque = taxa_saque  # taxa fixa por saque

    # sobrescreve método sacar (polimorfismo)
    # Pergunta: "Como cada tipo de conta pode ter regra de saque diferente?"
    # Resposta: Conta corrente permite saque considerando limite e taxa
    def sacar(self, valor):
        if valor <= 0:
            print("Saque inválido!")
            return
        total = valor + self.taxa_saque
        if self.saldo - total < -self.limite:
            print("Saldo insuficiente para saque + taxa!")
            return
        # realiza saque
        self._Conta__saldo -= valor
        self._registrar_transacao("SAQUE", valor)
        # aplica taxa se houver
        if self.taxa_saque > 0:
            self._Conta__saldo -= self.taxa_saque
            self._registrar_transacao("TAXA", self.taxa_saque, "Taxa de saque")

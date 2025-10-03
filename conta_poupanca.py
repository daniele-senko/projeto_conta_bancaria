from conta import Conta


# ContaPoupanca herda de Conta
# Pergunta: "Como garantir saldo não negativo?"
# Resposta: Sobrescrevemos método sacar e bloqueamos se saldo insuficiente
class ContaPoupanca(Conta):
    def __init__(self, cliente, saldo_inicial=0):
        super().__init__(cliente, saldo_inicial)

    def sacar(self, valor):
        if valor <= 0:
            print("Saque inválido!")
            return
        if valor > self.saldo:
            print("Saldo insuficiente! Conta poupança não permite negativo.")
            return
        self._Conta__saldo -= valor
        self._registrar_transacao("SAQUE", valor)

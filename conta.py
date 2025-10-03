from transacao import Transacao


# Classe base Conta
# Pergunta: "Como representar contas de forma genérica?"
# Resposta: Armazena número, cliente, saldo protegido e histórico de transações.
class Conta:
    numero_seq = 1000  # contador de números de conta (classe)

    def __init__(self, cliente, saldo_inicial=0):
        self.numero = Conta.numero_seq  # número único de conta
        Conta.numero_seq += 1
        self.cliente = cliente  # cliente vinculado à conta
        self.__saldo = saldo_inicial  # saldo protegido
        self.__transacoes = []  # histórico de transações

        if saldo_inicial > 0:
            self._registrar_transacao("DEPÓSITO", saldo_inicial, "Saldo inicial")

    # propriedade para acessar saldo (leitura controlada)
    # Pergunta: "Como proteger o saldo sem impedir leitura?"
    # Resposta: @property permite ver saldo sem alterar diretamente
    @property
    def saldo(self):
        return self.__saldo

    # método de depósito
    # Pergunta: "O que fazer se o valor for negativo?"
    # Resposta: Depósitos negativos não são permitidos
    def depositar(self, valor):
        if valor <= 0:
            print("Depósito inválido!")
            return
        self.__saldo += valor
        self._registrar_transacao("DEPÓSITO", valor)

    # método de saque (será sobrescrito nas subclasses)
    # Pergunta: "Como aplicar regras diferentes para cada tipo de conta?"
    # Resposta: Aqui não fazemos nada; cada subclasse implementa sua regra
    def sacar(self, valor):
        print("Saque não definido na conta base.")

    # método protegido para registrar transações
    # Pergunta: "Como organizar histórico de operações?"
    # Resposta: Cada operação é um objeto Transacao armazenado em lista privada
    def _registrar_transacao(self, tipo, valor, descricao=""):
        t = Transacao(tipo, valor, self.__saldo, descricao)
        self.__transacoes.append(t)

    # imprimir extrato atualizado para legibilidade
    # Pergunta: "Como mostrar extrato para o cliente?"
    # Resposta: Separadores, alinhamento e data formatada deixam mais claro
    def imprimir_extrato(self):
        print("=" * 50)
        print(f"EXTRATO - Conta {self.numero} - Cliente: {self.cliente.nome}")
        print("=" * 50)
        for t in self.__transacoes:
            data_formatada = t.data.strftime("%Y-%m-%d %H:%M:%S")
            print(
                f"{data_formatada} | {t.tipo:<8} | R$ {t.valor:>8.2f} | Saldo: R$ {t.saldo_pos:>8.2f} | {t.descricao}"
            )
        print("=" * 50)
        print()

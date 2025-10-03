from datetime import datetime


# Classe Transacao
# Pergunta: "Como guardar o histórico de transações?"
# Resposta: Cada operação realizada será um objeto desta classe, permitindo armazenar
# informações detalhadas de tipo, valor, saldo após operação e descrição.
class Transacao:
    def __init__(self, tipo, valor, saldo_pos, descricao=""):
        self.tipo = tipo  # tipo da operação: 'DEPÓSITO', 'SAQUE', 'TAXA'
        self.valor = valor  # valor da operação
        self.saldo_pos = saldo_pos  # saldo da conta após operação
        self.descricao = descricao  # descrição opcional
        self.data = datetime.now()  # data e hora da operação

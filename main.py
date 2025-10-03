from banco import Banco


# Função principal para testes
def main():
    # cria banco
    banco = Banco("Banco Fácil")

    # --- criar clientes ---
    alice = banco.criar_cliente("Alice", "111")
    bob = banco.criar_cliente("Bob", "222")

    # --- criar contas ---
    cc_alice = banco.criar_conta_corrente("111", 500, limite=200, taxa_saque=2)
    cp_alice = banco.criar_conta_poupanca("111", 1000)
    cp_bob = banco.criar_conta_poupanca("222", 300)

    # --- depósitos ---
    cc_alice.depositar(200)  # válido
    cp_bob.depositar(100)  # válido

    # --- saques ---
    cc_alice.sacar(600)  # teste limite + taxa
    cp_alice.sacar(150)  # válido
    cp_alice.sacar(2000)  # inválido

    # --- extratos ---
    cc_alice.imprimir_extrato()
    cp_alice.imprimir_extrato()
    cp_bob.imprimir_extrato()

    # --- verificar contas por cliente ---


    print(f"Alice tem {len(alice.contas)} contas")
    print(f"Bob tem {len(bob.contas)} contas")


if __name__ == "__main__":
    main()

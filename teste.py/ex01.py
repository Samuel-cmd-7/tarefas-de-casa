print("validador de desconto progressivo")

nome = input("digite o nome do cliente: ")
valor_total = float(input("digite o valor total do serviço (R$): "))
possui_cartao = input("possui cartão fidelidade? (Sim/Não): ").strip().lower()


if valor_total > 800 and possui_cartao == "sim":
    desconto = valor_total * 0.10
    valor_final = valor_total - desconto
    print("\nParabéns! Desconto de 10% aplicado.")
else:
    valor_final = valor_total
    print("\nvalor integral aplicado (sem desconto).")


print(f"cliente: {nome}")
print(f"valor final a pagar: R$ {valor_final:.2f}")

tem_chave = input("Você possui a chave do armário? (sim/não): ")

if tem_chave.lower() == "sim":
    nivel = int(input("Informe o nível de periculosidade da peça (1 a 5): "))
    
    if nivel >= 4:
        print("Uso de EPI obrigatório para retirada")
    else:
        print("Retirada autorizada")
else:
    print("Acesso negado")
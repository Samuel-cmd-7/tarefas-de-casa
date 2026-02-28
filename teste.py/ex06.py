print("Painel de controle da Oficina")
print("1 - Cadastrar novo veículo")
print("2 - Consultar ordem de serviço")
print("3 - Emitir nota fiscal")
print("4 - Sair do sistema")

opcao = input("Escolha uma opção: ")

if opcao == "1":
    print("Cadastrar novo veículo selecionado. ")
elif opcao == "2":
    print("Consultar ordem de serviço selecionada. ")
elif opcao == "3":
    print("Emitir nota fiscal selecionada. ")
elif opcao == "4":
    print("Saindo do sistema...")
else:
    print("Opção inválida. ")
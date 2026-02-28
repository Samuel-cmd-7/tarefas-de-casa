ocupado = False
tipo_servico = input("Digite o tipo de serviço: ")

if not ocupado or tipo_servico == "Emergência":
    print("Iniciando reparo")
else:
    print("Aguarde disponibilidade")
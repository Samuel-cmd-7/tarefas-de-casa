tipo_veiculo = input("Digite o tipo de veículo: ")

match tipo_veiculo:
    case "Carro":
        print("Setor A")
    case "Moto":
        print("Setor B")
    case "Caminhão":
        print("Setor C")
    case "Ônibus":
        print("Setor D")
    case _: 
        print("Veículo não identificado. Encaminhar para inspeção visual.")
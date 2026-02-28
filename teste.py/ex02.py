print("Classificador de Gravidade de Reparo")

km= int(input("Qual a quilometragem do seu veiculo? "))
if km > 10000: 
    print("Revisão básica (troca de oléo)")

if 10001 <= km <= 30000:
    print("Revisão intermediária (Filtros e freios)")
    
else:
    print("Revisão completa (Sistema de Arrefecimento e Suspensão)")


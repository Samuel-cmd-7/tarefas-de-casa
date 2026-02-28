tarefas= []
print("="*15)
print("💻Menu principal")
print("1. Adicionar nova tarefa")
print("2. Ver minhas tarefas")
print("3. Concluir/Remover tarefa")
print("4. sair do programa")
print("="*15)

while True:
    num = int(input("Digite a descrição da nova tarefa: "))
    if num == 4:
        break
    else:
        match num:
            case 1:
                newtarefa = input("Digite a sua nova tarefa: ")
                tarefas.append(newtarefa)
                print("Tarefa adicionada com sucesso!!")
            case 2:
                if not tarefas:
                    print("A lista está vazia.")
                else:
                    print("\n----Suas Tarefas----")
                    for i, tarefas in enumerate(tarefas, start=1):
                        print(f"{i} - {tarefas}")
            case 3:
                if not tarefas:
                    ("Não há tarefas para remover.")
                else:
                    print("\n----Suas tarefas----")
                    for i, tarefas in enumerate(tarefas, star=1):
                        print(f"{i} - {tarefas}")
                    remover = int(input("Digite a tarefa que deseja remover."))
                if 1 <= remover <= len(tarefas):
                    tarefas_removidas = tarefas.pop(remover - 1)
                    print(f"Tarefa{tarefas_removidas} removida com sucesso")
                else:
                    print("Número inválido")
            case _:
                print("Opção inválida. Tente novamente.")
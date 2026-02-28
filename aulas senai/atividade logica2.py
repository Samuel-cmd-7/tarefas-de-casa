RESET = "\033[0m"
NEGRITO = "\033[1m"
VERMELHO = "\033[31m"
VERDE = "\033[32m"
AMARELO = "\033[33m"
AZUL = "\033[34m"
CIANO = "\033[36m"

tarefas = []

while True:
    print(f"\n{AZUL}{'='*20}{RESET}")
    print(f"{CIANO}{NEGRITO}💻 MENU PRINCIPAL{RESET}")
    print(f"{AMARELO}1.{RESET} Adicionar tarefa")
    print(f"{AMARELO}2.{RESET} Ver tarefas")
    print(f"{AMARELO}3.{RESET} Concluir/Remover")
    print(f"{AMARELO}4.{RESET} Sair")
    print(f"{AZUL}{'='*20}{RESET}")

    try:
        opcao = input(f"{NEGRITO}Escolha uma opção: {RESET}")
        
        if opcao == "4":
            print(f"\n{AMARELO}Encerrando programa... Até logo! 👋{RESET}")
            break
            
        match opcao:
            case "1":
                nova_tarefa = input(f"\n{CIANO}Digite a nova tarefa: {RESET}")
                if nova_tarefa.strip():
                    tarefas.append(nova_tarefa)
                    print(f"{VERDE}✅ Tarefa adicionada!{RESET}")
                else:
                    print(f"{VERMELHO}❌ A tarefa não pode ser vazia.{RESET}")
            
            case "2":
                if not tarefas:
                    print(f"\n{AMARELO}⚠️ Sua lista está vazia.{RESET}")
                else:
                    print(f"\n{CIANO}{NEGRITO}--- MINHAS TAREFAS ---{RESET}")
                    for i, t in enumerate(tarefas, start=1):
                        print(f"{AZUL}{i}.{RESET} {t}")
            
            case "3":
                if not tarefas:
                    print(f"\n{VERMELHO}❌ Não há nada para remover.{RESET}")
                else:
                    print(f"\n{CIANO}{NEGRITO}--- SELECIONE PARA REMOVER ---{RESET}")
                    for i, t in enumerate(tarefas, start=1):
                        print(f"{AZUL}{i}.{RESET} {t}")
                    
                    try:
                        indice = int(input(f"\n{NEGRITO}Número da tarefa: {RESET}"))
                        if 1 <= indice <= len(tarefas):
                            removida = tarefas.pop(indice - 1)
                            print(f"{VERDE}🗑️ '{removida}' removida com sucesso!{RESET}")
                        else:
                            print(f"{VERMELHO}❌ Posição inválida!{RESET}")
                    except ValueError:
                        print(f"{VERMELHO}❌ Digite apenas números.{RESET}")
            
            case _:
                print(f"{VERMELHO}❌ Opção inválida!{RESET}")
                
    except KeyboardInterrupt:
        print(f"\n{AMARELO}Interrupção detectada. Saindo...{RESET}")
        break
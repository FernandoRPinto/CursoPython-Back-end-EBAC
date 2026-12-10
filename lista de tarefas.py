tarefas = {}

def adicionar_tarefa(tarefas):
    nome = input()
    if nome in tarefas:
        return "essa tarefa já existe"
    else:
        tarefa[nome] = False
        return f"Tarefa '{nome}' adicionada com sucesso!"

def listar_tarefas(tarefas):
    if not tarefas:
        return "tarefas nao cadastrada."
    else:
        resultado = []
        for nome, concluida in sorted(tarefas.items(), key=lambda item: item[0]):
            status = concluida if concluida else "nao concluida"
            resultado.append(f"{nome} - {status}")
        return "\n".join(resultado)

def remover_tarefa(tarefas):
    nome = input()
    if nome in tarefas:
        del tarefas[nome]
        return f"tarefa '{nome}' removida com sucesso."
    else:
        return "Erro: Tarefa não encontrada."

def marcar_concluida(tarefas):
    nome = input()
    if nome in tarefas:
        tarefas[nome] = True
        return f"Tarefa '{nome}' marcada como concluida."
    else:
        return "Erro: Tarefa não encontrada."

def exibir_menu():
    return (
        "menu:\n"
        "1 - Adicionar tarefa \n"
        "2 - Listar tarefa \n"
        "3 - Remover tarefa \n"
        "4 - Marcar tarefa como conluida \n"
        "5 - Sair \n"
    )

def main():
    while true:
        print(exibir_menu())
        opcao = input("Digite uma Opção: ").strip()

        if opção == "1":
           print(adicionar_tarefa(tarefas))
        elif opção == "2":
            print(listar_tarefas(tarefas))
        elif opção == "3":
            print(remover_tarefa(tarefas))
        elif opção == "4":
            print(marcar_concluida(tarefas))
        elif opção == "5":
            print("saindo do programa...")
            break
        else:
            print("Opção invalida. Tente Novamente.")

            if __name__ == "__main__":
                    main()
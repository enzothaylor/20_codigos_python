from os import system
system('cls')

tarefas = []

while True:
    print("\n1 - Adicionar\n2 - Listar\n3 - Sair")
    op = input("Escolha: ")

    if op == "1":
        t = input("Nova tarefa: ")
        tarefas.append(t)

    elif op == "2":
        print("\nTarefas:")
        for t in tarefas:
            print("-", t)

    elif op == "3":
        break

from os import system
system('cls')

usuarios = {}

while True:
    print("\n1 - Cadastrar\n2 - Login\n3 - Sair")
    op = input("Escolha: ")

    if op == "1":
        user = input("Usuário: ")
        senha = input("Senha: ")
        usuarios[user] = senha
        print("Cadastrado!")

    elif op == "2":
        user = input("Usuário: ")
        senha = input("Senha: ")

        if user in usuarios and usuarios[user] == senha:
            print("Login bem-sucedido!")
        else:
            print("Login falhou.")

    elif op == "3":
        break

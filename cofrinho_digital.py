from os import system
system('cls')

saldo = 0

while True:
    print("\n1 - Depositar\n2 - Retirar\n3 - Ver saldo\n4 - Sair")
    op = input("Escolha: ")

    if op == "1":
        v = float(input("Valor: "))
        saldo += v

    elif op == "2":
        v = float(input("Valor: "))
        saldo -= v

    elif op == "3":
        print("Saldo atual:", saldo)

    elif op == "4":
        break

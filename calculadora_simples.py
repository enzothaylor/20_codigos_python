from os import system
system('cls')

numero1 = float(input("Digite o número: "))
op = input("Digite a operação (+|-|/|*): ")

if op not in {"+","-","/","*"} :
    print("Operação Inválida!")
    exit()

numero2 = float(input("Digite um número: "))

if op == "+":
    print("Resultado: ", numero1 + numero2)

elif op == "-":
    print("Resultado: ", numero1 - numero2)

elif op == "/":
    print("Resultado: ", numero1 / numero2)

elif op == "*":
    print("Resultado: ", numero1 * numero2)

else:
    print("Operação Inválida!")
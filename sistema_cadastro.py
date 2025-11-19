from os import system
system('cls')

nome = input("Nome: ")
idade = input("Idade: ")
caminho = r"C:\Users\USER\Documents\20 Códigos Python\Clientes/clientes.txt"
with open(caminho, "a") as file:
    file.write(f"{nome}, {idade} anos\n")

print("Cadastro salvo!")
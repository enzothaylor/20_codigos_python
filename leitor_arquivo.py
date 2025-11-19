from os import system
system('cls')

arquivo = input("Nome do arquivo .txt: ")

with open(arquivo, "r") as f:
    texto = f.read()

print("Linhas:", len(texto.split("\n")))
print("Caracteres:", len(texto))

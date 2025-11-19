from os import system
system('cls')

texto = input("Digite um texto: ")

palavras = texto.split()
num_palavras = len(palavras)
num_caracteres = len(texto)

print("Palavras:", num_palavras)
print("Caracteres:", num_caracteres)


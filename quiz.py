from os import system
system('cls')

pontos = 0

res = input("Quanto é 5 + 5? ")
if res == "10":
    pontos += 1

res = input("Qual a capital do Brasil? ")
if res.lower() == "brasilia":
    pontos += 1

print("Pontuação:", pontos)

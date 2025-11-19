from os import system
system('cls')

import random

opcoes = ["pedra","papel","tesoura"]
bot = random.choice(opcoes)
usuario = input("Escolha Pedra, Papel ou Tesoura: ").lower()

if usuario not in opcoes:
    print("Opção Inválida")
    exit()

print("Computador: ", bot)

if usuario == bot:
    print("Empate!")

if usuario == bot:
    print("Empate!")
elif (usuario == "pedra" and bot == "tesoura") \
  or (usuario == "papel" and bot == "pedra") \
  or (usuario == "tesoura" and bot == "papel"):
    print("Você venceu!")
else:
    print("Você perdeu!")
from os import system
system('cls')

import random

nomes = ["Luna", "Kai", "Alex", "Maya", "Theo"]
sobrenomes = ["Rivers", "Storm", "Fox", "Blake"]

nome = random.choice(nomes)
sobrenome = random.choice(sobrenomes)

print("Nome gerado:", nome, sobrenome)

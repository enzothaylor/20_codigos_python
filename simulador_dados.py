from os import system
system('cls')

import random

dado = int(input("Qual dado deseja jogar? D(4/6/8/10/12/20): "))
print("Resultado:", random.randint(1, dado))

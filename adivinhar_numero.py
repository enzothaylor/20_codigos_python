from os import system
system('cls')
import random

numero = random.randint(1, 10)
tentativa = int(input("Adivinhe o número (1-10): "))

if tentativa == numero:
    print("Acertou!")
else:
    print("Errou! O número era", numero)

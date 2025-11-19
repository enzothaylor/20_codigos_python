from os import system
system('cls')

real = float(input("Valor em reais: "))

dolar = real / 5.5
euro = real / 6.0

print(f"Em dólar: {dolar:.2f}")
print(f"Em euro: {euro:.2f}")

from os import system
system('cls')

c = float(input("Digite a temperatura em Celsius: "))

f = c * 9/5 + 32
k = c + 273.15

print(f"Fahrenheit: {f}")
print(f"Kelvin: {k}")

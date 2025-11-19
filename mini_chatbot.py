from os import system
system('cls')

while True:
    msg = input("Você: ").lower()

    if msg == "oi":
        print("Bot: Oi! Tudo bem?")
    elif msg == "tchau":
        print("Bot: Até mais!")
        break
    else:
        print("Bot: Não entendi...")

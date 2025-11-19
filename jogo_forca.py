from os import system
system('cls')

palavra = "python"
tentativas = 6
letras = []

while tentativas > 0:
    exibicao = "".join([l if l in letras else "_" for l in palavra])
    print("Palavra:", exibicao)

    if "_" not in exibicao:
        print("Você venceu!")
        break

    chute = input("Letra: ")

    if chute in palavra:
        letras.append(chute)
    else:
        tentativas -= 1
        print("Errado! Tentativas restantes:", tentativas)

if tentativas == 0:
    print("Você perdeu! A palavra era:", palavra)

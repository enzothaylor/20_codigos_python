from os import system
system('cls')

import datetime

data = input("Digite a data (dd/mm/aaaa): ")
compromisso = input("Compromisso: ")

dia, mes, ano = map(int, data.split("/"))
data_formatada = datetime.date(ano, mes, dia)

print("Compromisso salvo para:", data_formatada)

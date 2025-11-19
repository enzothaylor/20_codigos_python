import random
import string

tamanhoSenha = 12
caracteres = "a","b","c","d","e","1","2","3","4","@",

senha = "".join(random.choice(caracteres) for _ in range(tamanhoSenha))
print("Senha Gerada: ",senha)
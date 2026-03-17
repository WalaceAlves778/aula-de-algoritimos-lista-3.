import random
import time

lista = []

for i in range(30):
    lista.append(random.randint(0,30))

print (lista)

alvo = int(input('digite um numero de 0 à 31:'))

inicio = time.time()

def buscaSequencial(lista, chave): 
    indice = 0
    for número in lista:
        if número == chave:
            return indice 
        indice = indice + 1
    return -1

fim = time.time()
tempo_de_execução = fim-inicio

print(buscaSequencial(lista, alvo))
print(f'{tempo_de_execução:.5f}')
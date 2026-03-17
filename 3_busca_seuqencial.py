import random
import time

inicio= time.time()
lista = []

for i in range(30):
    lista.append(random.randint(0,100))

menor = lista[0]

for n in lista:
    if n < menor:
        menor = n

def buscaSequencial(lista, chave): 
    n = len(lista)
    for índice in range(n):
        if lista[índice] == chave:
            return índice
    return -1
fim = time.time()
execução = fim-inicio
print(f'Na lista\n{lista}\no item {menor} é o menor item da lista encontradono índice: {buscaSequencial(lista, menor)}')
print(f'Concluido em:{execução:.5f}')
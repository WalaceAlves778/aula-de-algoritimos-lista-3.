import random
import time 

lista = []

for i in range(10000):
    lista.append(random.randint(0,500000))

# ordenando lista
ordenada = lista.sort()

# tratando duplicatas 
unica = list(set(lista))

seq_inicio = time.time()

chave = 300

def buscaSequencial(lista, chave): 
    indice = 0
    for número in lista:
        if número == chave:
            return indice 
    indice = indice + 1
    return -1

print(f'busca sequencial: {buscaSequencial(unica, chave)}')

seq_fim = time.time()
tempo_seq = seq_fim - seq_inicio
print(f'tempo da busca sequencial: {tempo_seq:.2f}')

seq_binaria_inicio = time.time()

def buscaBinária(lista, chave): 
    pos_ini = 0
    pos_fim = len(lista) - 1
    
    while pos_ini <= pos_fim:
        pos_meio = (pos_ini + pos_fim) // 2
        if lista[pos_meio] == chave:
            return pos_meio
        if lista[pos_meio] > chave: 
            pos_fim = pos_meio - 1
        if lista[pos_meio] < chave: 
            pos_ini = pos_meio + 1
    return -1

print(f'busca binaria: {buscaBinária(unica, chave)}')

seq_binaria_fim = time.time()
execuçao = seq_binaria_fim-seq_binaria_inicio
print(f'tempo da busca binária: {execuçao:.2f}')
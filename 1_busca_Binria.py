import random
import time 

lista = []

for i in range(10):
    lista.append(random.randint(0,100))

unica = list(set(lista))

chave = 10
inicio = time.time()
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
fim = time.time()

calc = fim-inicio
print(f'tempo de execução: {calc:.2f}')
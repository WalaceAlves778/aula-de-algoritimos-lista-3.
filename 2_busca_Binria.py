import random
import time 

init = time.time()
lista = []

for i in range(10000):
    lista.append(random.randint(0,100))

alvo = min(lista)

def main(entry, alvo):
    
    for i,j in enumerate(entry):
        return alvo, j
    return -1

print(main(lista, alvo))
end = time.time()
execução = end-init
print(f'execução em: {execução:.2f}')


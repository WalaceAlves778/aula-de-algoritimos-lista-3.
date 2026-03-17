import random

lista = []

for i in range(20):
    lista.append(random.randint(0,100))

# tratando duplicatas 
unica = list(set(lista))

def main(busca):
    
    for i, n in enumerate(busca):
        if n > 50:
            return print(f'index: {i}, valor: {n}')      
    return -1

main(unica)

print(unica)
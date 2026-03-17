import random
import time

inicio = time.time()
lista = []
lista2= []

for i in range(30):
    lista.append(random.randint(0,50))
    lista.extend([7])

alvo = 7 

def buscaSequencial(lista, chave): 
    indice = 0
    for numero in lista:
        if numero == chave:
            lista2.append(numero)
        indice += 1
    if len(lista2) > 0:
        return print('esse numero se repete',len(lista2),'vezes')
    else:
      return print('Nenhum duplicado encontrado')
    

print(buscaSequencial(lista, alvo))
fim = time.time()
total = fim-inicio
print(f'{total:.5f}')
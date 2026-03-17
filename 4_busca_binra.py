import random
import time

lista = []

condition = True

while condition:
    
    try:
        a= int(input('informe o número a ser inserido: '))
        condition = False
    except ValueError:
        print(' ERRO: Favor digitar um numero!')

def pos(item):
    if item == 0:
        return 'Zero'
    return item-1

print(f'O alvo deveria ser inserido no index: {pos(a)}')

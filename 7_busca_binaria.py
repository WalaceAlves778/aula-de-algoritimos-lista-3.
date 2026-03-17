import bisect

def contar_menores(lista_ordenada, x):
    
    return bisect.bisect_left(lista_ordenada, x)

minha_lista = [1, 2, 4, 4, 5, 7, 8, 10]
alvo = 5

resultado = contar_menores(minha_lista, alvo)
print(f"Elementos menores que {alvo}: {resultado}") 

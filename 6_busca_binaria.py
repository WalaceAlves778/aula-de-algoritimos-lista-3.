def busca_binaria_proximo(lista, alvo):
    
    if not lista:
        return None
    
    esquerda, direita = 0, len(lista) - 1
    
    
    while esquerda <= direita:
        meio = (esquerda + direita) // 2
        
        if lista[meio] == alvo:
            return meio 
        elif lista[meio] < alvo:
            esquerda = meio + 1
        else:
            direita = meio - 1
    
    if direita < 0:
        return 0 
    if esquerda >= len(lista):
        return len(lista) - 1 
    
   
    if abs(lista[esquerda] - alvo) < abs(lista[direita] - alvo):
        return esquerda
    else:
        return direita


numeros = [1, 3, 5, 8, 12, 15]

print(busca_binaria_proximo(numeros, 8))   

print(busca_binaria_proximo(numeros, 10))  

print(numeros[busca_binaria_proximo(numeros, 6)]) 

print(busca_binaria_proximo(numeros, -5)) 

print(busca_binaria_proximo(numeros, 100)) 

def busca_binaria_matriz(matriz, alvo):
    if not matriz or not matriz[0]:
        return False

    linhas = len(matriz)
    colunas = len(matriz[0])
    
    esquerda = 0
    direita = linhas * colunas - 1
    
    while esquerda <= direita:
        meio = (esquerda + direita) // 2
        
        elemento_meio = matriz[meio // colunas][meio % colunas]
        
        if elemento_meio == alvo:
            return True 
        elif elemento_meio < alvo:
            esquerda = meio + 1
        else:
            direita = meio - 1
            
    return False 

matriz_4x4 = [
    [ 1,  5,  9, 13],
    [ 2,  6, 10, 14],
    [ 3,  7, 11, 15],
    [ 4,  8, 12, 16]
]


target = 10
resultado = busca_binaria_matriz(matriz_4x4, target)
print(f"O número {target} está na matriz? {resultado}") 

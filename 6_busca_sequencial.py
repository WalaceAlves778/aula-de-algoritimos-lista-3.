def buscar_na_matriz(matriz, alvo):
  
    for i in range(3):
    
        for j in range(3):
          
            if matriz[i][j] == alvo:
                return f"Número {alvo} encontrado na posição ({i}, {j})"
    
    return f"Número {alvo} não encontrado na matriz."

minha_matriz = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

numero = 50
resultado = buscar_na_matriz(minha_matriz, numero)
print(resultado)

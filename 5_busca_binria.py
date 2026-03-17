def busca_binaria_nomes(lista, nome_procurado):
   
    nome_alvo = nome_procurado.lower()
    esquerda = 0
    direita = len(lista) - 1

    while esquerda <= direita:
        meio = (esquerda + direita) // 2
        elemento_central = lista[meio].lower()

        if elemento_central == nome_alvo:
            return meio  
        elif elemento_central < nome_alvo:
            esquerda = meio + 1
        else:
            direita = meio - 1
            
    return -1  

nomes = ["Ana", "Bruno", "Carlos", "Daniela", "Eduardo"]

busca = "cArLoS"

resultado = busca_binaria_nomes(nomes, busca)
if resultado != -1:
    print(f"Nome '{busca}' encontrado na posição: {resultado}")
else:
    print(f"Nome '{busca}' não encontrado.")

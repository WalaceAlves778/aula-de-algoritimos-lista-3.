import time

lista = ['eduardo', 'vinicius', 'rodrigo', 'jussara', 'andressa']
inicio = time.time()
def encontrar_alvo(lista_nomes, nome_alvo):

    alvo_minusculo = nome_alvo.lower()

    for i, nome in enumerate(lista):
        if nome.lower() == alvo_minusculo:
            return i
    return -1
fim = time.time()
execução = fim-inicio     
print(encontrar_alvo(lista, 'andressa'))
print(f'{execução:.5f}')
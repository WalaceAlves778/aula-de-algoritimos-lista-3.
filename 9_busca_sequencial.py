lista = [('João', 3.5),('Victor', 5), ('Vitória', 7), ('Amélia', 9), ('Amanda',6.4)]

def buscarAluno(entry):

    for nome, nota in entry: 
        if nome[0] == 'A' and nota>=7:
            return print(nome)
    return print('Não encontrado')

buscarAluno(lista)

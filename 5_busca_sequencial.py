alunos = [
    {"nome": "José", "idade": 12},
    {"nome": "João", "idade": 34},
    {"nome": "Antônio", "idade": 15},
    {"nome": "Francisco", "idade": 45},
    {"nome": "Maria", "idade": 29}
]

def Encontrar_Adultos(buscar):
    for aluno in buscar:
        if aluno['idade'] >=18:
            return aluno['nome']

print(Encontrar_Adultos(alunos))
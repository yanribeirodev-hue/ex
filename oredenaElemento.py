alunos = [
    {"nome": "Yan", "nota": 9},
    {"nome": "Roberto", "nota": 5},
    {"nome": "Ronaldinho", "nota": 7}
]
ordenados = sorted(alunos, key=lambda aluno: aluno["nota"])
print(ordenados)
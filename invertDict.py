alunos = {"Yan": 22, "Carlinhos": 24, "Ronaldinho": 30}
print("Antes:", alunos)
invertido ={}
for chave, valor in alunos.items():
    invertido[valor] = chave
print("Depois:", invertido)
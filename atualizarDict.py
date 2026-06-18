dict1 = {'a': 1, 'b': 2, 'c': 3}
print(f"dicionario antes de atualizar \n {dict1}")
def atualizarChave(dict,chave, novo_valor):
    if chave in dict:
        dict[chave] = novo_valor
        print(f"Chave {chave} atualizada para {novo_valor}")
    else:
        print(f"Chave {chave} nao encontrada")

atualizarChave(dict1, 'c', 555)
print(f"Atualizado para: {dict1}")
print("-------Atulizando para uma chave q n existe--------------")

atualizarChave(dict1, 'abc', 87)
print(f"Dicionario despois de atualizado: {dict1}")
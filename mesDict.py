def ler_dicionario():
    dicionario = {}

    for i in range(3):
        chave = input("Digite a chave: ")
        valor = int(input("Digite o valor: "))

        dicionario[chave] = valor

    return dicionario

print("Primeiro dicionário:")
dict1 = ler_dicionario()

print("\nSegundo dicionário:")
dict2 = ler_dicionario()

def mesclar(d1, d2):
    d_mesclado = {}

    for chave, valor in d1.items():
        if chave in d_mesclado:
            raise ValueError(f"Chave repetida: {chave}")

        d_mesclado[chave] = valor

    for chave, valor in d2.items():
        if chave in d_mesclado:
            raise ValueError(f"Chave repetida: {chave}")

        d_mesclado[chave] = valor

    return d_mesclado

try:
    resultado = mesclar(dict1, dict2)
    print("\nDicionários mesclados:", resultado)
except ValueError as e:
    print("Erro:", e)

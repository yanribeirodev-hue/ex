quant = int(input("Digite a quantidade de numeros: "))
numeros = []

# Pede 3 números ao usuário
for i in range(quant):
    num = int(input(f"Digite o {i+1}º número: "))
    numeros.append(num)

maior = max(numeros)
print(f"O maior número é: {maior}")
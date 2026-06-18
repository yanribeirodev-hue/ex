import operator
print("--------------------CONTAGEM DE NUMEROS REPETIDOS--------------------")
lista = list(map(int, input("Digite os números separados por espaço: ").split()))

numero = int(input("Qual número deseja contar? "))

print(operator.countOf(lista, numero))
listaTuplas = [
    ("nome", "Ana"),
    ("idade", 18),
    ("cidade", "Brasília")
]

print(f"Lista de tuplas: {listaTuplas}")


dict = {}

for chave, valor in listaTuplas:
    dict[chave] = valor

print(f"\nDicionário:{dict}")

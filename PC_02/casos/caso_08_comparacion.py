
# Caso 8: Comparación de elementos

# Lista de códigos de envíos registrados
elementos = [
    "ENV-001",
    "ENV-002",
    "ENV-003",
    "ENV-002",
    "ENV-005",
    "ENV-001"
]

comparaciones = 0
duplicados = []

print("\n" + "=" * 50)
print("       COMPARACIÓN DE ELEMENTOS")
print("=" * 50)

# Comparación de los elementos de la lista
for i in range(len(elementos)):
    for j in range(i + 1, len(elementos)):
        comparaciones += 1

        if elementos[i] == elementos[j]:
            duplicados.append(elementos[i])
            print("Elemento repetido:", elementos[i])

print("-" * 50)
print("RESUMEN DEL PROCESAMIENTO")
print("-" * 50)
print("Total de elementos:", len(elementos))
print("Comparaciones realizadas:", comparaciones)

if len(duplicados) > 0:
    print("Cantidad de coincidencias:", len(duplicados))
else:
    print("No se encontraron elementos repetidos.")

print("=" * 50 + "\n")

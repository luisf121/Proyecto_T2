
# Caso 10: Búsqueda binaria

# Lista de códigos de envíos ordenada
envios = [
    "ENV-001",
    "ENV-002",
    "ENV-003",
    "ENV-004",
    "ENV-005",
    "ENV-006",
    "ENV-007"
]

codigo_buscar = "ENV-006"

# Límites de búsqueda
inicio = 0
fin = len(envios) - 1

comparaciones = 0
posicion = -1

print("\n" + "=" * 50)
print("          BÚSQUEDA BINARIA DE ENVÍOS")
print("=" * 50)

# Proceso de búsqueda
while inicio <= fin:
    medio = (inicio + fin) // 2
    comparaciones += 1

    print(f"Comparación {comparaciones}: "
          f"{envios[medio]}")

    if envios[medio] == codigo_buscar:
        posicion = medio
        break

    elif envios[medio] < codigo_buscar:
        inicio = medio + 1

    else:
        fin = medio - 1

# Presentación de resultados
print("-" * 50)
print("RESUMEN DE LA BÚSQUEDA")
print("-" * 50)
print("Código buscado:", codigo_buscar)

if posicion != -1:
    print("Resultado: Envío encontrado")
    print("Posición:", posicion)
else:
    print("Resultado: Envío no encontrado")

print("Comparaciones realizadas:", comparaciones)
print("=" * 50 + "\n")

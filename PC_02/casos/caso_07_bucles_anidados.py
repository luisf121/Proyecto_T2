
# Caso 7: Comparación de envíos mediante bucles anidados

# Lista de códigos de envíos
envios = [
    "ENV-001",
    "ENV-002",
    "ENV-003",
    "ENV-004"
]

comparaciones = 0

print("\n" + "=" * 50)
print("       COMPARACIÓN DE REGISTROS DE ENVÍOS")
print("=" * 50)

# Comparación de cada envío con los siguientes
for i in range(len(envios)):
    for j in range(i + 1, len(envios)):
        comparaciones += 1

        print(f"Comparación {comparaciones}: "
              f"{envios[i]} con {envios[j]}")

print("-" * 50)
print("RESUMEN DEL PROCESAMIENTO")
print("-" * 50)
print("Total de envíos:", len(envios))
print("Total de comparaciones:", comparaciones)
print("=" * 50 + "\n")

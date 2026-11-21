
# Caso 9: Recorrido de una matriz de envíos

# Matriz: filas = días y columnas = destinos
envios = [
    [12, 15, 10],
    [8,  11, 14],
    [16, 9,  13]
]

dias = ["Lunes", "Martes", "Miércoles"]
destinos = ["Pisco", "Ica", "Chincha"]

total_paquetes = 0

print("\n" + "=" * 55)
print("          REPORTE DE ENVÍOS POR DESTINO")
print("=" * 55)

# Recorrido de filas y columnas
for i in range(len(envios)):
    print(f"\n{dias[i]}:")

    for j in range(len(envios[i])):
        cantidad = envios[i][j]
        total_paquetes += cantidad

        print(f"  {destinos[j]}: {cantidad} paquetes")

print("\n" + "-" * 55)
print("RESUMEN DEL PROCESAMIENTO")
print("-" * 55)
print("Cantidad de días:", len(envios))
print("Destinos registrados:", len(destinos))
print("Total de paquetes:", total_paquetes)
print("=" * 55 + "\n")

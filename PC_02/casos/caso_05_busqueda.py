
# Caso 5: Búsqueda lineal de un envío por código

# Lista de códigos de envíos registrados
envios = [
    "ENV-001",
    "ENV-002",
    "ENV-003",
    "ENV-004",
    "ENV-005"
]

# Código que se desea buscar
codigo_buscar = "ENV-004"

# Variable para almacenar la posición encontrada
posicion = -1
comparaciones = 0

# Recorrido secuencial de la lista
for i in range(len(envios)):
    comparaciones += 1

    if envios[i] == codigo_buscar:
        posicion = i
        break

# Presentación de resultados
print("BÚSQUEDA DE ENVÍO")
print("Código buscado:", codigo_buscar)

if posicion != -1:
    print("Envío encontrado en la posición:", posicion)
else:
    print("El envío no se encuentra registrado.")

print("Cantidad de comparaciones:", comparaciones)

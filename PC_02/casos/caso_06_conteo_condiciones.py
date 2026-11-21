
# Caso 6: Clasificación y conteo de envíos por estado

# Lista de estados de los envíos registrados
estados_envios = [
    "Pendiente",
    "En tránsito",
    "Entregado",
    "En tránsito",
    "Incidencia",
    "Entregado",
    "Pendiente",
    "Entregado"
]

# Inicialización de contadores
pendientes = 0
en_transito = 0
entregados = 0
incidencias = 0

# Recorrido y clasificación de los envíos
for estado in estados_envios:

    if estado == "Pendiente":
        pendientes += 1

    elif estado == "En tránsito":
        en_transito += 1

    elif estado == "Entregado":
        entregados += 1

    elif estado == "Incidencia":
        incidencias += 1

# Presentación de resultados
print("REPORTE DE ESTADOS DE ENVÍOS")
print("Total de envíos:", len(estados_envios))
print("Pendientes:", pendientes)
print("En tránsito:", en_transito)
print("Entregados:", entregados)
print("Con incidencias:", incidencias)

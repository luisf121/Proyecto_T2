
# Caso 4: Cálculo del peso total de los paquetes

# Lista de pesos de los paquetes registrados (kg)
pesos_paquetes = [12.5, 8.0, 15.5, 10.0, 6.5]

# Variable acumuladora
peso_total = 0

# Recorrido y acumulación de los pesos
for peso in pesos_paquetes:
    peso_total += peso

# Presentación del resultado
print("REPORTE DE PESO DE PAQUETES")
print("Cantidad de paquetes:", len(pesos_paquetes))
print("Peso total:", peso_total, "kg")

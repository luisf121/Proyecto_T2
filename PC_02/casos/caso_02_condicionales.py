
# Caso 2: Verificación del estado de un envío

estado_envio = "En tránsito"

print("VERIFICACIÓN DEL ENVÍO")
print("Estado registrado:")
print(estado_envio)

if estado_envio == "Pendiente":
    print("El envío está pendiente de procesamiento.")

elif estado_envio == "En tránsito":
    print("El envío se encuentra en camino a su destino.")

elif estado_envio == "Entregado":
    print("El envío fue entregado satisfactoriamente.")

elif estado_envio == "Incidencia":
    print("El envío presenta una incidencia.")

else:
    print("Estado de envío no reconocido.")
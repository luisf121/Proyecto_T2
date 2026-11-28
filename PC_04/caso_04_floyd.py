"""
CASO 04 - PREGUNTA 2: ALGORITMO DE FLOYD-WARSHALL (Programación Dinámica)
Curso: Análisis de algoritmos y Estructuras de Programación

Calcula la distancia mínima entre todos los pares de ciudades de una red de
rutas de transporte, y reconstruye la ruta más corta entre dos ciudades.

Ejecución:
    python caso_04_floyd.py          (interfaz gráfica, requiere Tkinter)
    python caso_04_floyd.py --demo   (caso de prueba por consola)

Enfoque de programación dinámica:
    D_k[i][j] = menor distancia de i a j usando solo los nodos 0..k como
    intermedios.
        D_k[i][j] = min(D_{k-1}[i][j], D_{k-1}[i][k] + D_{k-1}[k][j])

Complejidad:
    Tiempo:  O(n^3)  (tres bucles anidados)
    Espacio: O(n^2)  (matriz de distancias y matriz de siguientes)
"""

import sys

INF = float("inf")

CIUDADES_EJEMPLO = ["Lima", "Pisco", "Ica", "Arequipa", "Cusco"]
MATRIZ_EJEMPLO = [
    # Lima  Pisco  Ica  Arequipa Cusco   (km, INF = sin ruta directa)
    [0,     235,   INF, INF,     INF],
    [235,   0,     70,  INF,     INF],
    [INF,   70,    0,   565,     INF],
    [INF,   INF,   565, 0,       320],
    [INF,   INF,   INF, 320,     0],
]


def floyd(matriz):
    """Devuelve (distancias, siguiente). Los pesos deben ser >= 0."""
    n = len(matriz)
    dist = [fila[:] for fila in matriz]
    sig = [[j if i != j and matriz[i][j] != INF else None for j in range(n)]
           for i in range(n)]

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    sig[i][j] = sig[i][k]
    return dist, sig


def ruta(sig, i, j):
    """Lista de nodos de la ruta más corta de i a j (vacía si no existe)."""
    if i == j:
        return [i]
    if sig[i][j] is None:
        return []
    camino = [i]
    while i != j:
        i = sig[i][j]
        camino.append(i)
    return camino


def formatear_matriz(nombres, matriz):
    ancho = max(len(n) for n in nombres) + 2
    ancho = max(ancho, 7)
    lineas = ["".ljust(ancho) + "".join(n.rjust(ancho) for n in nombres)]
    for i, fila in enumerate(matriz):
        celdas = "".join(("INF" if v == INF else f"{v:g}").rjust(ancho) for v in fila)
        lineas.append(nombres[i].ljust(ancho) + celdas)
    return "\n".join(lineas)


def resumen(nombres, matriz, origen=None, destino=None):
    dist, sig = floyd(matriz)
    txt = ["MATRIZ INICIAL (distancia directa, km)", formatear_matriz(nombres, matriz),
           "", "MATRIZ FINAL (distancia mínima entre todos los pares)",
           formatear_matriz(nombres, dist)]
    if origen is not None and destino is not None:
        camino = ruta(sig, origen, destino)
        txt.append("")
        if camino:
            txt.append(f"Ruta {nombres[origen]} -> {nombres[destino]}: "
                       + " -> ".join(nombres[x] for x in camino)
                       + f"  ({dist[origen][destino]:g} km)")
        else:
            txt.append(f"No existe ruta de {nombres[origen]} a {nombres[destino]}.")
    return "\n".join(txt)


def parsear(texto):
    """Primera línea: nombres separados por coma. Luego una fila por ciudad."""
    lineas = [l.strip() for l in texto.strip().splitlines() if l.strip()]
    if len(lineas) < 3:
        raise ValueError("Ingresa los nombres y al menos 2 filas.")
    nombres = [x.strip() for x in lineas[0].split(",")]
    n = len(nombres)
    if len(lineas) - 1 != n:
        raise ValueError(f"Hay {n} ciudades, se esperaban {n} filas de distancias.")
    matriz = []
    for num, linea in enumerate(lineas[1:], 1):
        fila = []
        for v in linea.replace(",", " ").split():
            fila.append(INF if v.upper() == "INF" else float(v))
        if len(fila) != n:
            raise ValueError(f"Fila {num}: se esperaban {n} valores.")
        if any(x < 0 for x in fila):
            raise ValueError(f"Fila {num}: no se permiten distancias negativas.")
        matriz.append(fila)
    for i in range(n):
        matriz[i][i] = 0
    return nombres, matriz


def a_texto(nombres, matriz):
    filas = [", ".join(nombres)]
    for fila in matriz:
        filas.append(" ".join("INF" if v == INF else f"{v:g}" for v in fila))
    return "\n".join(filas)


def ejecutar_gui():
    import tkinter as tk
    from tkinter import ttk, messagebox

    ventana = tk.Tk()
    ventana.title("Caso 04 - Algoritmo de Floyd (Programación Dinámica)")
    ventana.geometry("900x680")

    ttk.Label(ventana, text="ALGORITMO DE FLOYD-WARSHALL",
              font=("Arial", 18, "bold")).pack(pady=8)
    ttk.Label(ventana, text="Línea 1: ciudades separadas por coma. Luego una fila de "
                            "distancias por ciudad (INF = sin ruta directa).").pack()

    entrada = tk.Text(ventana, width=70, height=7, font=("Courier", 10))
    entrada.pack(pady=6)
    entrada.insert("1.0", a_texto(CIUDADES_EJEMPLO, MATRIZ_EJEMPLO))

    barra = ttk.Frame(ventana)
    barra.pack(pady=4)
    ttk.Label(barra, text="Origen:").pack(side="left")
    combo_o = ttk.Combobox(barra, width=14, state="readonly")
    combo_o.pack(side="left", padx=4)
    ttk.Label(barra, text="Destino:").pack(side="left")
    combo_d = ttk.Combobox(barra, width=14, state="readonly")
    combo_d.pack(side="left", padx=4)

    salida = tk.Text(ventana, font=("Courier", 10), wrap="none")
    salida.pack(fill="both", expand=True, padx=12, pady=10)

    def calcular():
        try:
            nombres, matriz = parsear(entrada.get("1.0", "end"))
        except ValueError as error:
            messagebox.showerror("Dato inválido", str(error))
            return
        combo_o["values"] = combo_d["values"] = nombres
        if combo_o.get() not in nombres:
            combo_o.current(0)
        if combo_d.get() not in nombres:
            combo_d.current(len(nombres) - 1)
        salida.delete("1.0", "end")
        salida.insert("1.0", resumen(nombres, matriz,
                                     nombres.index(combo_o.get()),
                                     nombres.index(combo_d.get())))

    ttk.Button(barra, text="Calcular", command=calcular).pack(side="left", padx=8)
    calcular()
    ventana.mainloop()


if __name__ == "__main__":
    if "--demo" in sys.argv:
        print(resumen(CIUDADES_EJEMPLO, MATRIZ_EJEMPLO, 0, 4))
    else:
        ejecutar_gui()

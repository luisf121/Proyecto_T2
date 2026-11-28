"""
CASO 04 - PREGUNTA 1: PROBLEMA DE LA MOCHILA 0/1 (Programación Dinámica)
Curso: Análisis de algoritmos y Estructuras de Programación

Determina qué paquetes cargar en un vehículo de capacidad limitada para
maximizar el valor transportado. Cada paquete se carga completo o no se carga.

Ejecución:
    python caso_04_mochila.py          (interfaz gráfica, requiere Tkinter)
    python caso_04_mochila.py --demo   (caso de prueba por consola)

Enfoque de programación dinámica:
    dp[i][w] = máximo valor usando los primeros i paquetes con capacidad w.
        si peso_i > w : dp[i][w] = dp[i-1][w]
        si no         : dp[i][w] = max(dp[i-1][w], dp[i-1][w-peso_i] + valor_i)

Complejidad:
    Tiempo:  O(n * W)  (n paquetes, W capacidad)
    Espacio: O(n * W)  por la tabla; la reconstrucción de la solución es O(n).
"""

import sys

PAQUETES_EJEMPLO = [
    ("Electrodomésticos", 12, 400),
    ("Textiles", 4, 120),
    ("Medicinas", 2, 300),
    ("Repuestos", 6, 180),
    ("Alimentos", 8, 150),
]
CAPACIDAD_EJEMPLO = 15


def mochila(items, capacidad):
    """Devuelve (valor_máximo, índices_elegidos, tabla_dp).

    items: lista de tuplas (nombre, peso, valor) con pesos enteros.
    """
    n = len(items)
    dp = [[0] * (capacidad + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        _, peso, valor = items[i - 1]
        for w in range(capacidad + 1):
            dp[i][w] = dp[i - 1][w]                      # no llevar el paquete
            if peso <= w:                                # llevarlo, si cabe
                dp[i][w] = max(dp[i][w], dp[i - 1][w - peso] + valor)

    # Reconstrucción: se recorre la tabla desde el final hacia atrás.
    elegidos = []
    w = capacidad
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            elegidos.append(i - 1)
            w -= items[i - 1][1]
    elegidos.reverse()

    return dp[n][capacidad], elegidos, dp


def formatear_tabla(items, capacidad, dp):
    """Texto con la tabla dp alineada."""
    ancho = max(4, len(str(max(max(f) for f in dp))) + 1)
    cab = "Paquete".ljust(22) + "".join(f"{w:>{ancho}}" for w in range(capacidad + 1))
    lineas = [cab, "-" * len(cab)]
    for i, fila in enumerate(dp):
        nombre = "(sin paquetes)" if i == 0 else items[i - 1][0]
        lineas.append(nombre[:21].ljust(22) + "".join(f"{v:>{ancho}}" for v in fila))
    return "\n".join(lineas)


def resumen(items, capacidad):
    valor, elegidos, dp = mochila(items, capacidad)
    peso = sum(items[i][1] for i in elegidos)
    txt = ["TABLA DE PROGRAMACIÓN DINÁMICA (filas = paquetes, columnas = capacidad)", ""]
    txt.append(formatear_tabla(items, capacidad, dp))
    txt.append("")
    txt.append(f"Valor máximo: {valor}")
    txt.append(f"Peso usado:   {peso} / {capacidad}")
    txt.append("Paquetes elegidos:")
    for i in elegidos:
        txt.append(f"  - {items[i][0]} (peso {items[i][1]}, valor {items[i][2]})")
    return "\n".join(txt)


def parsear_paquetes(texto):
    """Cada línea: nombre peso valor. Lanza ValueError si hay datos inválidos."""
    items = []
    for num, linea in enumerate(texto.strip().splitlines(), 1):
        if not linea.strip():
            continue
        partes = linea.rsplit(None, 2)
        if len(partes) != 3:
            raise ValueError(f"Línea {num}: usa «nombre peso valor».")
        nombre, peso, valor = partes
        peso, valor = int(peso), int(valor)
        if peso <= 0 or valor < 0:
            raise ValueError(f"Línea {num}: peso > 0 y valor >= 0.")
        items.append((nombre, peso, valor))
    if not items:
        raise ValueError("Ingresa al menos un paquete.")
    return items


def ejecutar_gui():
    import tkinter as tk
    from tkinter import ttk, messagebox

    ventana = tk.Tk()
    ventana.title("Caso 04 - Problema de la Mochila (Programación Dinámica)")
    ventana.geometry("900x620")

    ttk.Label(ventana, text="PROBLEMA DE LA MOCHILA 0/1",
              font=("Arial", 18, "bold")).pack(pady=8)

    marco = ttk.Frame(ventana)
    marco.pack(fill="x", padx=12)

    izq = ttk.Frame(marco)
    izq.pack(side="left", fill="y")
    ttk.Label(izq, text="Paquetes (nombre peso valor):").pack(anchor="w")
    entrada = tk.Text(izq, width=34, height=8, font=("Courier", 10))
    entrada.pack()
    entrada.insert("1.0", "\n".join(f"{n} {p} {v}" for n, p, v in PAQUETES_EJEMPLO))

    der = ttk.Frame(marco)
    der.pack(side="left", padx=15, anchor="n")
    ttk.Label(der, text="Capacidad del vehículo (kg):").pack(anchor="w")
    capacidad = ttk.Spinbox(der, from_=1, to=60, width=6)
    capacidad.set(str(CAPACIDAD_EJEMPLO))
    capacidad.pack(anchor="w", pady=4)

    salida = tk.Text(ventana, font=("Courier", 10), wrap="none")
    salida.pack(fill="both", expand=True, padx=12, pady=10)

    def calcular():
        try:
            items = parsear_paquetes(entrada.get("1.0", "end"))
            cap = int(capacidad.get())
            if not 1 <= cap <= 60:
                raise ValueError("La capacidad debe estar entre 1 y 60.")
        except ValueError as error:
            messagebox.showerror("Dato inválido", str(error))
            return
        salida.delete("1.0", "end")
        salida.insert("1.0", resumen(items, cap))

    ttk.Button(der, text="Calcular", command=calcular).pack(anchor="w", pady=6)
    calcular()
    ventana.mainloop()


if __name__ == "__main__":
    if "--demo" in sys.argv:
        print(resumen(PAQUETES_EJEMPLO, CAPACIDAD_EJEMPLO))
    else:
        ejecutar_gui()

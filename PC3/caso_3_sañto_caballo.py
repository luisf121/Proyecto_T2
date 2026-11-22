"""
CASO 03 - PREGUNTA 2: SALTO DEL CABALLO
Curso: Análisis de algoritmos y Estructuras de Programación

Busca mediante backtracking un recorrido del caballo que visite todas las
casillas del tablero exactamente una vez y presenta el resultado en una GUI.

Ejecución:
    python caso_03_salto_caballo.py

Complejidad:
    Tiempo: O(8^(n²)) como cota superior aproximada sin considerar podas.
    Espacio: O(n²) para el tablero y O(n²) para la pila recursiva.
"""

import tkinter as tk
from tkinter import ttk, messagebox


MOVIMIENTOS = [
    (2, 1), (1, 2), (-1, 2), (-2, 1),
    (-2, -1), (-1, -2), (1, -2), (2, -1)
]


def resolver_salto_caballo(tamano, fila_inicial=0, columna_inicial=0):
    """
    Retorna una matriz con el orden de visita de cada casilla.
    Retorna None si no encuentra un recorrido.
    """
    tablero = [[-1 for _ in range(tamano)] for _ in range(tamano)]
    tablero[fila_inicial][columna_inicial] = 0

    def contar_salidas(fila, columna):
        cantidad = 0
        for df, dc in MOVIMIENTOS:
            nf, nc = fila + df, columna + dc
            if (0 <= nf < tamano and 0 <= nc < tamano
                    and tablero[nf][nc] == -1):
                cantidad += 1
        return cantidad

    def obtener_opciones(fila, columna):
        opciones = []
        for df, dc in MOVIMIENTOS:
            nf, nc = fila + df, columna + dc
            if (0 <= nf < tamano and 0 <= nc < tamano
                    and tablero[nf][nc] == -1):
                opciones.append((nf, nc))

        # Heurística de Warnsdorff: prioriza casillas con menos salidas.
        opciones.sort(key=lambda posicion:
                      contar_salidas(posicion[0], posicion[1]))
        return opciones

    def backtracking(fila, columna, paso):
        # Caso base: se visitaron todas las casillas.
        if paso == tamano * tamano - 1:
            return True

        for nf, nc in obtener_opciones(fila, columna):
            tablero[nf][nc] = paso + 1

            if backtracking(nf, nc, paso + 1):
                return True

            # Retroceso: se deshace el movimiento que no llevó a solución.
            tablero[nf][nc] = -1

        return False

    if backtracking(fila_inicial, columna_inicial, 0):
        return tablero
    return None


class AplicacionCaballo:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Caso 03 - Salto del Caballo")
        self.ventana.geometry("650x650")
        self.ventana.resizable(False, False)

        ttk.Label(
            ventana, text="SALTO DEL CABALLO",
            font=("Arial", 18, "bold")
        ).pack(pady=12)

        controles = ttk.Frame(ventana)
        controles.pack(pady=5)

        ttk.Label(controles, text="Tamaño del tablero:").pack(side="left")
        self.tamano = ttk.Combobox(
            controles, values=[5, 6, 7, 8],
            width=5, state="readonly"
        )
        self.tamano.set("5")
        self.tamano.pack(side="left", padx=6)

        ttk.Button(
            controles, text="Buscar recorrido",
            command=self.buscar
        ).pack(side="left", padx=5)

        self.canvas = tk.Canvas(
            ventana, width=500, height=500,
            bg="white", highlightthickness=1,
            highlightbackground="#999999"
        )
        self.canvas.pack(pady=12)

        self.estado = ttk.Label(
            ventana, text="Selecciona el tamaño y busca un recorrido."
        )
        self.estado.pack(pady=4)

        ttk.Label(
            ventana,
            text="El número de cada casilla indica el orden en que el caballo "
                 "la visita. El recorrido no repite casillas.",
            wraplength=600
        ).pack(pady=5)

        self.tablero = None
        self.dibujar()

    def buscar(self):
        n = int(self.tamano.get())
        self.estado.config(text="Buscando recorrido. Por favor, espera...")
        self.ventana.update_idletasks()

        self.tablero = resolver_salto_caballo(n)
        self.dibujar()

        if self.tablero is None:
            self.estado.config(
                text=f"No se encontró un recorrido para el tablero {n} × {n}."
            )
        else:
            self.estado.config(
                text=f"¡Recorrido encontrado! Se visitaron las {n*n} casillas."
            )

    def dibujar(self):
        self.canvas.delete("all")
        n = int(self.tamano.get())
        margen = 20
        lado = 460 / n

        for fila in range(n):
            for columna in range(n):
                x1 = margen + columna * lado
                y1 = margen + fila * lado
                x2 = x1 + lado
                y2 = y1 + lado

                color = "#f0d9b5" if (fila + columna) % 2 == 0 else "#b58863"
                self.canvas.create_rectangle(
                    x1, y1, x2, y2, fill=color, outline="white"
                )

                if self.tablero is not None:
                    numero = self.tablero[fila][columna] + 1
                    self.canvas.create_text(
                        (x1 + x2) / 2, (y1 + y2) / 2,
                        text=str(numero),
                        font=("Arial", max(8, int(20 - n)), "bold"),
                        fill="#17324d"
                    )

        # Une las casillas según el orden de visita para visualizar la ruta.
        if self.tablero is not None:
            posiciones = {}
            for fila in range(n):
                for columna in range(n):
                    paso = self.tablero[fila][columna]
                    posiciones[paso] = (
                        margen + columna * lado + lado / 2,
                        margen + fila * lado + lado / 2
                    )

            for paso in range(n * n - 1):
                x1, y1 = posiciones[paso]
                x2, y2 = posiciones[paso + 1]
                self.canvas.create_line(
                    x1, y1, x2, y2, fill="#1769aa", width=2
                )


if __name__ == "__main__":
    ventana = tk.Tk()
    app = AplicacionCaballo(ventana)
    ventana.mainloop()

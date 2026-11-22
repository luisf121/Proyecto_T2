"""
CASO 03 - PREGUNTA 1: TORRES DE HANOI
Curso: Análisis de algoritmos y Estructuras de Programación

Resuelve las Torres de Hanoi mediante recursividad y muestra los movimientos
en una interfaz gráfica (Tkinter).

Ejecución:
    python caso_03_torres_hanoi.py

Complejidad:
    Tiempo: O(2^n), porque se realizan 2^n - 1 movimientos.
    Espacio: O(n), por la profundidad máxima de las llamadas recursivas.
"""

import tkinter as tk
from tkinter import ttk, messagebox


def torres_hanoi(n, origen, auxiliar, destino, movimientos):
    """Agrega a la lista la secuencia de movimientos para trasladar n discos."""
    if n == 1:
        movimientos.append((origen, destino))
        return

    # Primero se trasladan n-1 discos a la torre auxiliar.
    torres_hanoi(n - 1, origen, destino, auxiliar, movimientos)

    # Luego se mueve el disco más grande hacia la torre destino.
    movimientos.append((origen, destino))

    # Finalmente se trasladan los n-1 discos sobre el disco más grande.
    torres_hanoi(n - 1, auxiliar, origen, destino, movimientos)


class AplicacionHanoi:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Caso 03 - Torres de Hanoi")
        self.ventana.geometry("760x510")
        self.ventana.resizable(False, False)

        self.n = 3
        self.torres = []
        self.movimientos = []
        self.paso = 0
        self.after_id = None
        self.reproduciendo = False

        ttk.Label(
            ventana, text="TORRES DE HANOI",
            font=("Arial", 18, "bold")
        ).pack(pady=10)

        controles = ttk.Frame(ventana)
        controles.pack(pady=5)

        ttk.Label(controles, text="Número de discos (2-8):").pack(side="left")
        self.entrada = ttk.Spinbox(controles, from_=2, to=8, width=5)
        self.entrada.set("3")
        self.entrada.pack(side="left", padx=6)

        ttk.Button(controles, text="Generar solución",
                   command=self.generar).pack(side="left", padx=4)
        ttk.Button(controles, text="Siguiente movimiento",
                   command=self.siguiente).pack(side="left", padx=4)
        ttk.Button(controles, text="Reproducir",
                   command=self.reproducir).pack(side="left", padx=4)
        ttk.Button(controles, text="Detener",
                   command=self.detener).pack(side="left", padx=4)

        self.canvas = tk.Canvas(
            ventana, width=700, height=300,
            bg="white", highlightthickness=1,
            highlightbackground="#999999"
        )
        self.canvas.pack(padx=15, pady=10)

        self.estado = ttk.Label(ventana, text="Presiona «Generar solución».")
        self.estado.pack(pady=4)

        ttk.Label(
            ventana,
            text="Objetivo: trasladar todos los discos de la torre A a la torre C, "
                 "utilizando B como auxiliar y sin colocar un disco grande sobre uno pequeño.",
            wraplength=710
        ).pack(pady=4)

        self.generar()

    def generar(self):
        self.detener()
        try:
            n = int(self.entrada.get())
            if not 2 <= n <= 8:
                raise ValueError
        except ValueError:
            messagebox.showerror("Dato inválido", "Ingresa entre 2 y 8 discos.")
            return

        self.n = n
        self.torres = [list(range(n, 0, -1)), [], []]
        self.movimientos = []
        self.paso = 0
        torres_hanoi(n, 0, 1, 2, self.movimientos)
        self.dibujar()
        self.estado.config(
            text=f"Solución generada: {len(self.movimientos)} movimientos. "
                 "Presiona «Siguiente movimiento» o «Reproducir»."
        )

    def dibujar(self):
        self.canvas.delete("all")
        base_y = 250
        centros = [125, 350, 575]

        self.canvas.create_line(35, base_y, 665, base_y, width=3)
        for i, centro in enumerate(centros):
            self.canvas.create_line(centro, 65, centro, base_y,
                                    width=5, fill="#555555")
            self.canvas.create_text(
                centro, 272, text=f"TORRE {['A', 'B', 'C'][i]}",
                font=("Arial", 11, "bold")
            )

            for nivel, disco in enumerate(self.torres[i]):
                y = base_y - (nivel + 1) * 23
                ancho = 22 + disco * 14
                self.canvas.create_rectangle(
                    centro - ancho, y, centro + ancho, y + 19,
                    fill="#438bd1", outline="#24578d"
                )
                self.canvas.create_text(
                    centro, y + 9, text=str(disco),
                    fill="white", font=("Arial", 9, "bold")
                )

    def siguiente(self):
        if self.paso >= len(self.movimientos):
            self.estado.config(text="¡Proceso terminado! Todos los discos están en C.")
            return

        origen, destino = self.movimientos[self.paso]
        disco = self.torres[origen].pop()
        self.torres[destino].append(disco)
        self.paso += 1
        self.dibujar()

        nombres = ["A", "B", "C"]
        self.estado.config(
            text=f"Movimiento {self.paso}/{len(self.movimientos)}: "
                 f"disco {disco} de torre {nombres[origen]} a torre {nombres[destino]}."
        )

    def reproducir(self):
        if self.paso >= len(self.movimientos):
            self.generar()
        self.reproduciendo = True
        self.animar()

    def animar(self):
        if not self.reproduciendo:
            return
        self.siguiente()
        if self.paso < len(self.movimientos):
            self.after_id = self.ventana.after(650, self.animar)
        else:
            self.reproduciendo = False

    def detener(self):
        self.reproduciendo = False
        if self.after_id is not None:
            self.ventana.after_cancel(self.after_id)
            self.after_id = None


if __name__ == "__main__":
    ventana = tk.Tk()
    app = AplicacionHanoi(ventana)
    ventana.mainloop()

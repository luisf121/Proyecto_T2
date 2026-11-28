"""
CASO 05: DETECCIÓN PROBABILISTA DE FRAUDE EN TRANSACCIONES BANCARIAS
Curso: Análisis de algoritmos y Estructuras de Programación

Asigna una probabilidad de fraude a cada transacción con un modelo basado en
probabilidades condicionales (Bayes ingenuo) y la clasifica como riesgo
Bajo, Medio o Alto.

Ejecución:
    python caso_05_fraude.py          (interfaz gráfica, requiere Tkinter)
    python caso_05_fraude.py --demo   (casos de prueba por consola)

Modelo:
    P(F | e) = P(F) * prod P(e_i | F)
               -----------------------------------------------
               P(F) * prod P(e_i | F) + P(¬F) * prod P(e_i | ¬F)
    con las evidencias e_i: monto, hora, frecuencia y ubicación, supuestas
    condicionalmente independientes dado el estado (fraude / no fraude).

Complejidad por transacción: O(1) (cuatro consultas a tablas y un producto).
Dependencias: solo biblioteca estándar (tkinter, sqlite3). Los gráficos se
dibujan sobre un Canvas de Tkinter.
Nota: las probabilidades son supuestos didácticos, no datos reales de un banco.
"""

import os
import sqlite3
import sys
from datetime import datetime

# ---------------------------------------------------------------- Modelo
P_FRAUDE = 0.05   # probabilidad a priori de que una transacción sea fraude

# P(categoría | fraude) y P(categoría | no fraude) para cada evidencia.
TABLAS = {
    "monto": {            # categorías: <500, 500-2000, 2000-5000, >5000 (S/)
        "fraude": [0.10, 0.20, 0.30, 0.40],
        "normal": [0.70, 0.20, 0.08, 0.02],
    },
    "hora": {             # categorías: diurna (06-21 h), nocturna (22-05 h)
        "fraude": [0.35, 0.65],
        "normal": [0.92, 0.08],
    },
    "frecuencia": {       # operaciones en 24 h: 1-2, 3-5, más de 5
        "fraude": [0.20, 0.30, 0.50],
        "normal": [0.80, 0.17, 0.03],
    },
    "ubicacion": {        # habitual, otra ciudad, otro país
        "fraude": [0.20, 0.30, 0.50],
        "normal": [0.90, 0.08, 0.02],
    },
}

UBICACIONES = ["Habitual", "Otra ciudad", "Otro país"]
UMBRAL_MEDIO = 0.30
UMBRAL_ALTO = 0.70


def categoria_monto(monto):
    if monto < 500:
        return 0
    if monto < 2000:
        return 1
    if monto < 5000:
        return 2
    return 3


def categoria_hora(hora):
    return 0 if 6 <= hora <= 21 else 1


def categoria_frecuencia(n):
    if n <= 2:
        return 0
    if n <= 5:
        return 1
    return 2


def probabilidad_fraude(monto, hora, frecuencia, ubicacion):
    """ubicacion: índice en UBICACIONES. Devuelve P(fraude | evidencias)."""
    cats = {
        "monto": categoria_monto(monto),
        "hora": categoria_hora(hora),
        "frecuencia": categoria_frecuencia(frecuencia),
        "ubicacion": ubicacion,
    }
    p_f = P_FRAUDE
    p_n = 1 - P_FRAUDE
    for evidencia, c in cats.items():
        p_f *= TABLAS[evidencia]["fraude"][c]
        p_n *= TABLAS[evidencia]["normal"][c]
    return p_f / (p_f + p_n)


def clasificar(prob):
    if prob >= UMBRAL_ALTO:
        return "Alto"
    if prob >= UMBRAL_MEDIO:
        return "Medio"
    return "Bajo"


# ------------------------------------------------------------- Historial
RUTA_BD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "historial.db")


class Historial:
    def __init__(self, ruta=RUTA_BD):
        self.con = sqlite3.connect(ruta)
        self.con.execute(
            "CREATE TABLE IF NOT EXISTS analisis ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, fecha TEXT, monto REAL, "
            "hora INTEGER, frecuencia INTEGER, ubicacion TEXT, "
            "probabilidad REAL, riesgo TEXT)"
        )
        self.con.commit()

    def guardar(self, monto, hora, frecuencia, ubicacion, prob, riesgo):
        self.con.execute(
            "INSERT INTO analisis (fecha, monto, hora, frecuencia, ubicacion, "
            "probabilidad, riesgo) VALUES (?,?,?,?,?,?,?)",
            (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), monto, hora,
             frecuencia, ubicacion, prob, riesgo))
        self.con.commit()

    def todos(self):
        return self.con.execute(
            "SELECT fecha, monto, hora, frecuencia, ubicacion, probabilidad, riesgo "
            "FROM analisis ORDER BY id DESC").fetchall()

    def sospechosas(self):
        return self.con.execute(
            "SELECT fecha, monto, hora, frecuencia, ubicacion, probabilidad, riesgo "
            "FROM analisis WHERE riesgo IN ('Medio','Alto') "
            "ORDER BY probabilidad DESC").fetchall()

    def conteo_por_riesgo(self):
        datos = dict(self.con.execute(
            "SELECT riesgo, COUNT(*) FROM analisis GROUP BY riesgo").fetchall())
        return [datos.get(r, 0) for r in ("Bajo", "Medio", "Alto")]

    def montos_y_probs(self):
        return self.con.execute(
            "SELECT monto, probabilidad FROM analisis").fetchall()


# ------------------------------------------------------------------- GUI
COLORES = {"Bajo": "#3aa655", "Medio": "#f0a30a", "Alto": "#d63b3b"}


def ejecutar_gui():
    import tkinter as tk
    from tkinter import ttk, messagebox

    historial = Historial()
    ventana = tk.Tk()
    ventana.title("Caso 05 - Detección probabilista de fraude")
    ventana.geometry("860x620")

    ttk.Label(ventana, text="ANÁLISIS DE RIESGO DE FRAUDE",
              font=("Arial", 18, "bold")).pack(pady=8)
    pestanas = ttk.Notebook(ventana)
    pestanas.pack(fill="both", expand=True, padx=10, pady=6)

    # ----- Pestaña 1: formulario
    tab_form = ttk.Frame(pestanas)
    pestanas.add(tab_form, text="Analizar transacción")

    form = ttk.Frame(tab_form)
    form.pack(pady=15)
    ttk.Label(form, text="Monto (S/):").grid(row=0, column=0, sticky="e", pady=4)
    e_monto = ttk.Entry(form, width=14)
    e_monto.grid(row=0, column=1, padx=8)
    ttk.Label(form, text="Hora (0-23):").grid(row=1, column=0, sticky="e", pady=4)
    e_hora = ttk.Spinbox(form, from_=0, to=23, width=12)
    e_hora.set("12")
    e_hora.grid(row=1, column=1, padx=8)
    ttk.Label(form, text="Operaciones últimas 24 h:").grid(row=2, column=0, sticky="e", pady=4)
    e_frec = ttk.Spinbox(form, from_=1, to=50, width=12)
    e_frec.set("1")
    e_frec.grid(row=2, column=1, padx=8)
    ttk.Label(form, text="Ubicación del cliente:").grid(row=3, column=0, sticky="e", pady=4)
    c_ubic = ttk.Combobox(form, values=UBICACIONES, state="readonly", width=12)
    c_ubic.current(0)
    c_ubic.grid(row=3, column=1, padx=8)

    indicador = tk.Canvas(tab_form, width=420, height=110, highlightthickness=0)
    indicador.pack(pady=10)

    def dibujar_indicador(prob=None, riesgo=None):
        indicador.delete("all")
        indicador.create_rectangle(10, 20, 410, 50, outline="#888888")
        if prob is None:
            indicador.create_text(210, 85, text="Sin análisis todavía", fill="#666666")
            return
        indicador.create_rectangle(10, 20, 10 + 400 * prob, 50,
                                   fill=COLORES[riesgo], outline="")
        for umbral in (UMBRAL_MEDIO, UMBRAL_ALTO):
            x = 10 + 400 * umbral
            indicador.create_line(x, 15, x, 55, fill="#444444", dash=(3, 2))
        indicador.create_text(210, 85, fill=COLORES[riesgo], font=("Arial", 14, "bold"),
                              text=f"Riesgo {riesgo.upper()} - Probabilidad de fraude: {prob:.1%}")

    dibujar_indicador()

    # ----- Pestaña 2: historial
    tab_hist = ttk.Frame(pestanas)
    pestanas.add(tab_hist, text="Historial")
    columnas = ("Fecha", "Monto", "Hora", "Frec.", "Ubicación", "Prob.", "Riesgo")

    def crear_tabla(padre):
        tabla = ttk.Treeview(padre, columns=columnas, show="headings", height=15)
        for c in columnas:
            tabla.heading(c, text=c)
            tabla.column(c, width=100 if c != "Fecha" else 150, anchor="center")
        for riesgo, color in COLORES.items():
            tabla.tag_configure(riesgo, foreground=color)
        tabla.pack(fill="both", expand=True, padx=8, pady=8)
        return tabla

    tabla_hist = crear_tabla(tab_hist)

    # ----- Pestaña 3: reporte de sospechosas
    tab_sosp = ttk.Frame(pestanas)
    pestanas.add(tab_sosp, text="Transacciones sospechosas")
    ttk.Label(tab_sosp, text="Riesgo Medio o Alto, ordenadas por probabilidad.").pack(pady=4)
    tabla_sosp = crear_tabla(tab_sosp)

    # ----- Pestaña 4: gráficos
    tab_graf = ttk.Frame(pestanas)
    pestanas.add(tab_graf, text="Gráficos")
    lienzo = tk.Canvas(tab_graf, width=820, height=440, bg="white", highlightthickness=0)
    lienzo.pack(pady=6)

    def llenar(tabla, filas):
        tabla.delete(*tabla.get_children())
        for f in filas:
            tabla.insert("", "end", tags=(f[6],), values=(
                f[0], f"{f[1]:.2f}", f[2], f[3], f[4], f"{f[5]:.1%}", f[6]))

    def dibujar_graficos():
        lienzo.delete("all")
        # Gráfico de barras: cantidad por nivel de riesgo.
        cuentas = historial.conteo_por_riesgo()
        lienzo.create_text(210, 20, text="Transacciones por nivel de riesgo",
                           font=("Arial", 12, "bold"))
        maximo = max(cuentas) or 1
        for i, (nivel, n) in enumerate(zip(("Bajo", "Medio", "Alto"), cuentas)):
            x = 60 + i * 110
            alto = 280 * n / maximo
            lienzo.create_rectangle(x, 340 - alto, x + 70, 340, fill=COLORES[nivel], outline="")
            lienzo.create_text(x + 35, 330 - alto, text=str(n))
            lienzo.create_text(x + 35, 355, text=nivel)
        lienzo.create_line(40, 340, 400, 340)

        # Dispersión: monto vs probabilidad.
        lienzo.create_text(620, 20, text="Monto vs probabilidad de fraude",
                           font=("Arial", 12, "bold"))
        lienzo.create_rectangle(470, 50, 800, 340, outline="#888888")
        puntos = historial.montos_y_probs()
        monto_max = max([m for m, _ in puntos] + [1000])
        for m, p in puntos:
            x = 470 + 330 * min(m / monto_max, 1)
            y = 340 - 290 * p
            lienzo.create_oval(x - 4, y - 4, x + 4, y + 4,
                               fill=COLORES[clasificar(p)], outline="")
        lienzo.create_text(635, 365, text=f"Monto (0 a S/ {monto_max:,.0f})")
        lienzo.create_text(455, 195, text="P", anchor="e")

    def refrescar():
        llenar(tabla_hist, historial.todos())
        llenar(tabla_sosp, historial.sospechosas())
        dibujar_graficos()

    def analizar():
        try:
            monto = float(e_monto.get().replace(",", "."))
            hora = int(e_hora.get())
            frec = int(e_frec.get())
            if monto <= 0 or not 0 <= hora <= 23 or frec < 1:
                raise ValueError
        except ValueError:
            messagebox.showerror("Dato inválido",
                                 "Monto > 0, hora entre 0 y 23 y frecuencia >= 1.")
            return
        ubic = c_ubic.current()
        prob = probabilidad_fraude(monto, hora, frec, ubic)
        riesgo = clasificar(prob)
        historial.guardar(monto, hora, frec, UBICACIONES[ubic], prob, riesgo)
        dibujar_indicador(prob, riesgo)
        refrescar()

    ttk.Button(tab_form, text="Analizar Riesgo", command=analizar).pack(pady=4)
    refrescar()
    ventana.mainloop()


def demo():
    casos = [
        ("Compra pequeña, de día, habitual", 150, 14, 1, 0),
        ("Monto alto de día, habitual", 3000, 15, 2, 0),
        ("Monto alto, de noche, otra ciudad", 3000, 2, 2, 1),
        ("Monto muy alto, noche, 8 operaciones, otro país", 8000, 3, 8, 2),
    ]
    print(f"{'Caso':<52}{'P(fraude)':>10}  Riesgo")
    for desc, monto, hora, frec, ubic in casos:
        p = probabilidad_fraude(monto, hora, frec, ubic)
        print(f"{desc:<52}{p:>10.2%}  {clasificar(p)}")


if __name__ == "__main__":
    if "--demo" in sys.argv:
        demo()
    else:
        ejecutar_gui()

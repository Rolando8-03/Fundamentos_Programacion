import tkinter as tk
import random
import math

TAM_TABLERO = 10
BARCOS = {
    "Portaaviones": 5,
    "Acorazado": 4,
    "Submarino": 3,
    "Patrullero": 2
}

TAM_CASILLA = 30  # base de cada loseta isométrica

def iso_coords(i, j):
    """Convierte coordenadas de grilla a coordenadas isométricas."""
    x = (j - i) * TAM_CASILLA + 300
    y = (j + i) * TAM_CASILLA // 2 + 50
    return x, y

class BatallaNavalIsometrica:
    def __init__(self, root):
        self.root = root
        self.root.title("Batalla Naval - Vista Isométrica")
        controls = tk.Frame(root, padx=12, pady=8)
        controls.pack(fill="x")
        self.estado = tk.StringVar()
        tk.Label(controls, textvariable=self.estado).pack(side="left")
        tk.Button(controls, text="Nueva partida", command=self.reiniciar).pack(side="right")
        self.canvas = tk.Canvas(root, width=700, height=600, bg="lightblue")
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.disparo)
        self.reiniciar()

    def reiniciar(self):
        self.canvas.delete("all")
        self.matriz = [["agua" for _ in range(TAM_TABLERO)] for _ in range(TAM_TABLERO)]
        self.barcos_restantes = sum(BARCOS.values())
        self.disparos = 0
        self.casillas_id = {}
        self.colocar_barcos()
        self.dibujar_tablero()
        self.actualizar_estado()

    def actualizar_estado(self):
        aciertos = sum(BARCOS.values()) - self.barcos_restantes
        self.estado.set(f"Disparos: {self.disparos}  Aciertos: {aciertos}  Fallos: {self.disparos - aciertos}")

    def colocar_barcos(self):
        for nombre, tam in BARCOS.items():
            colocado = False
            while not colocado:
                orientacion = random.choice(["H", "V"])
                fila = random.randint(0, TAM_TABLERO - 1)
                col = random.randint(0, TAM_TABLERO - 1)

                if orientacion == "H" and col + tam <= TAM_TABLERO:
                    if all(self.matriz[fila][col + i] == "agua" for i in range(tam)):
                        for i in range(tam):
                            self.matriz[fila][col + i] = "barco"
                        colocado = True
                elif orientacion == "V" and fila + tam <= TAM_TABLERO:
                    if all(self.matriz[fila + i][col] == "agua" for i in range(tam)):
                        for i in range(tam):
                            self.matriz[fila + i][col] = "barco"
                        colocado = True

    def dibujar_tablero(self):
        for i in range(TAM_TABLERO):
            for j in range(TAM_TABLERO):
                x, y = iso_coords(i, j)
                puntos = [
                    (x, y),
                    (x + TAM_CASILLA, y + TAM_CASILLA // 2),
                    (x, y + TAM_CASILLA),
                    (x - TAM_CASILLA, y + TAM_CASILLA // 2),
                ]
                id_casilla = self.canvas.create_polygon(puntos, outline="black", fill="lightblue")
                self.casillas_id[id_casilla] = (i, j)

    def disparo(self, evento):
        if self.barcos_restantes == 0:
            return
        clic_x, clic_y = evento.x, evento.y
        casilla_seleccionada = None

        for id_poly, (i, j) in self.casillas_id.items():
            coords = self.canvas.coords(id_poly)
            poly = [(coords[k], coords[k + 1]) for k in range(0, len(coords), 2)]
            if self.punto_en_poligono(clic_x, clic_y, poly):
                casilla_seleccionada = (i, j)
                break

        if casilla_seleccionada:
            i, j = casilla_seleccionada
            estado = self.matriz[i][j]
            x, y = iso_coords(i, j)
            color = "white"

            if estado == "agua":
                self.matriz[i][j] = "fallo"
                color = "white"
            elif estado == "barco":
                self.matriz[i][j] = "tocado"
                color = "red"
                self.barcos_restantes -= 1

                if self.barcos_restantes == 0:
                    self.canvas.create_text(350, 30, text="¡Has ganado!", fill="green", font=("Arial", 24, "bold"))

            puntos = [
                (x, y),
                (x + TAM_CASILLA, y + TAM_CASILLA // 2),
                (x, y + TAM_CASILLA),
                (x - TAM_CASILLA, y + TAM_CASILLA // 2),
            ]
            self.canvas.create_polygon(puntos, outline="black", fill=color)
            self.disparos += 1
            self.actualizar_estado()

    def punto_en_poligono(self, x, y, poligono):
        n = len(poligono)
        dentro = False
        j = n - 1
        for i in range(n):
            xi, yi = poligono[i]
            xj, yj = poligono[j]
            if ((yi > y) != (yj > y)) and \
               (x < (xj - xi) * (y - yi) / (yj - yi + 1e-6) + xi):
                dentro = not dentro
            j = i
        return dentro

if __name__ == "__main__":
    root = tk.Tk()
    juego = BatallaNavalIsometrica(root)
    root.mainloop()

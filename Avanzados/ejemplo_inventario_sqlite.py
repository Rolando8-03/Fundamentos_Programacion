import tkinter as tk
from tkinter import ttk
from tkinter import PhotoImage
import sqlite3
from tkinter import messagebox

class InventarioApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Inventario TechSolutions S.A.")

        # Ajustar ventana a la pantalla
        ancho = self.root.winfo_screenwidth()
        alto = self.root.winfo_screenheight()
        self.root.geometry(f"{ancho}x{alto}")
        self.root.minsize(800, 600)

        # Cambiar ícono (debe ser .ico)
        try:
            self.root.iconbitmap("icono.ico")  # Cambia por la ruta de tu icono
        except Exception:
            pass  # Si no encuentra el icono, sigue sin error

        # Estilo suave para ttk
        style = ttk.Style(self.root)
        style.theme_use('clam')
        style.configure('TFrame', background='#f5f6fa')
        style.configure('TLabel', background='#f5f6fa', font=('Segoe UI', 20, 'bold'))
        style.configure('TButton', font=('Segoe UI', 14), padding=10, relief='flat', background='#dcdde1')
        style.map('TButton',
                  background=[('active', '#a5b1c2')],
                  relief=[('pressed', 'sunken'), ('!pressed', 'flat')])

        self.conn = sqlite3.connect('inventario.db')
        self.crear_tablas()
        self.menu_principal()

    def menu_principal(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        frame_menu = ttk.Frame(self.root, padding=30)
        frame_menu.pack(expand=True, fill='both')

        ttk.Label(frame_menu, text="Inventario TechSolutions S.A.", font=("Segoe UI", 28, "bold")).pack(pady=40)

        # Cargar imágenes (deben ser PNG o GIF, tamaño 64x64 recomendado)
        try:
            self.img_inventario = PhotoImage(file="inventario.png")
            self.img_agregar = PhotoImage(file="agregar.png")
            self.img_atras = PhotoImage(file="atras.png")
        except Exception:
            self.img_inventario = self.img_agregar = self.img_atras = None

        botones_frame = ttk.Frame(frame_menu)
        botones_frame.pack(pady=40)

        # Crear botones cuadrados con imágenes y efectos
        botones = [
            {"texto": "Ver Inventario", "comando": self.mostrar_inventario, "imagen": self.img_inventario},
            {"texto": "Agregar productos", "comando": self.mostrar_agregar_productos, "imagen": self.img_agregar},
            {"texto": "Atrás", "comando": self.root.quit, "imagen": self.img_atras}
        ]

        for i, btn in enumerate(botones):
            b = tk.Button(
                botones_frame,
                text=btn["texto"],
                image=btn["imagen"],
                compound="top",
                width=140, height=140,
                font=("Segoe UI", 12, "bold"),
                bg="#dcdde1", fg="#222f3e",
                bd=0, relief="flat",
                activebackground="#a5b1c2",
                cursor="hand2",
                highlightthickness=2,
                highlightbackground="#c8d6e5"
            )
            b.config(command=btn["comando"])
            b.grid(row=0, column=i, padx=30, pady=10, sticky="nsew")

            # Efecto hover
            b.bind("<Enter>", lambda e, btn=b: btn.config(bg="#a5b1c2"))
            b.bind("<Leave>", lambda e, btn=b: btn.config(bg="#dcdde1"))

    def crear_tablas(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                cantidad INTEGER,
                costo REAL,
                precio_venta REAL
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS min_max (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                producto_id INTEGER,
                minimo INTEGER,
                maximo INTEGER,
                FOREIGN KEY (producto_id) REFERENCES productos (id)
            )
        ''')
        self.conn.commit()
        # ...resto del código igual...
        def mostrar_inventario(self):
            for widget in self.root.winfo_children():
                widget.destroy()
            frame = ttk.Frame(self.root, padding=30)
            frame.pack(expand=True, fill='both')
            ttk.Label(frame, text="Inventario", font=("Segoe UI", 24, "bold")).pack(pady=40)
            ttk.Button(frame, text="Volver al menú", command=self.menu_principal).pack(pady=20)

    def mostrar_agregar_productos(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        frame = ttk.Frame(self.root, padding=30)
        frame.pack(expand=True, fill='both')
        ttk.Label(frame, text="Agregar productos", font=("Segoe UI", 24, "bold")).pack(pady=40)
        ttk.Button(frame, text="Volver al menú", command=self.menu_principal).pack(pady=20)

if __name__ == "__main__":
    root = tk.Tk()
    app = InventarioApp(root)
    root.mainloop()
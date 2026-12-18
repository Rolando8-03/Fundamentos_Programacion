import csv
import math
import tkinter as tk
from tkinter import ttk
from tkinter import PhotoImage
import sqlite3
from tkinter import filedialog, messagebox, simpledialog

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
        self.conn.execute('PRAGMA foreign_keys = ON')
        self.root.protocol('WM_DELETE_WINDOW', self.cerrar)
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
            {"texto": "Salir", "comando": self.cerrar, "imagen": self.img_atras}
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
        cursor.execute('''CREATE TABLE IF NOT EXISTS movimientos (
            id INTEGER PRIMARY KEY, producto_id INTEGER NOT NULL REFERENCES productos(id),
            cambio INTEGER NOT NULL, fecha TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )''')
        self.conn.commit()

    def cerrar(self):
        self.conn.close()
        self.root.destroy()

    def agregar_producto(self, nombre, cantidad, costo, precio, minimo):
        if not nombre.strip() or any(not math.isfinite(value) or value < 0 for value in (cantidad, costo, precio, minimo)):
            raise ValueError('Ingresá un nombre y valores no negativos.')
        with self.conn:
            cursor = self.conn.execute(
                'INSERT INTO productos (nombre, cantidad, costo, precio_venta) VALUES (?, ?, ?, ?)',
                (nombre.strip(), cantidad, costo, precio),
            )
            self.conn.execute('INSERT INTO min_max (producto_id, minimo) VALUES (?, ?)', (cursor.lastrowid, minimo))
            if cantidad:
                self.conn.execute('INSERT INTO movimientos (producto_id, cambio) VALUES (?, ?)', (cursor.lastrowid, cantidad))

    def registrar_movimiento(self, producto, cambio):
        if cambio == 0:
            raise ValueError('El movimiento debe ser distinto de cero.')
        with self.conn:
            result = self.conn.execute(
                'UPDATE productos SET cantidad=COALESCE(cantidad,0)+? WHERE id=? AND COALESCE(cantidad,0)+?>=0',
                (cambio, producto, cambio),
            )
            if result.rowcount != 1:
                raise ValueError('El producto no existe o la cantidad dejaría existencias negativas.')
            self.conn.execute('INSERT INTO movimientos (producto_id, cambio) VALUES (?, ?)', (producto, cambio))

    def productos(self):
        return self.conn.execute('''
            SELECT p.id, p.nombre, COALESCE(p.cantidad, 0), p.costo, p.precio_venta,
                COALESCE((SELECT MAX(minimo) FROM min_max WHERE producto_id=p.id), 0)
            FROM productos p ORDER BY p.nombre, p.id
        ''').fetchall()

    def mostrar_inventario(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        frame = ttk.Frame(self.root, padding=24)
        frame.pack(expand=True, fill='both')
        ttk.Label(frame, text='Inventario', font=('Segoe UI', 22, 'bold')).pack(anchor='w')
        columns = ('Producto', 'Cantidad', 'Costo', 'Precio', 'Mínimo')
        grid = ttk.Treeview(frame, columns=columns, show='headings', selectmode='browse')
        for col in columns:
            grid.heading(col, text=col)
            grid.column(col, width=140 if col == 'Producto' else 88, stretch=True)
        grid.tag_configure('bajo', background='#ffe4ab', foreground='#332200')
        for product_id, name, count, cost, price, minimum in self.productos():
            tags = ('bajo',) if count <= minimum else ()
            grid.insert('', 'end', iid=str(product_id), values=(name, count, cost, price, minimum), tags=tags)
        grid.pack(fill='both', expand=True, pady=10)
        ttk.Label(frame, text='Amarillo indica existencias en el mínimo o por debajo.').pack(anchor='w')

        def movimiento(signo):
            selected = grid.selection()
            if not selected:
                messagebox.showinfo('Inventario', 'Seleccioná un producto.')
                return
            count = simpledialog.askinteger('Movimiento', 'Cantidad:', minvalue=1, parent=self.root)
            if count is not None:
                try:
                    self.registrar_movimiento(int(selected[0]), signo * count)
                except ValueError as error:
                    messagebox.showerror('Movimiento', str(error))
                else:
                    self.mostrar_inventario()

        def exportar():
            path = filedialog.asksaveasfilename(defaultextension='.csv', filetypes=[('CSV', '*.csv')])
            if path:
                try:
                    with open(path, 'w', encoding='utf-8-sig', newline='') as output:
                        writer = csv.writer(output)
                        writer.writerow(columns)
                        writer.writerows(row[1:] for row in self.productos())
                except OSError as error:
                    messagebox.showerror('Exportar', str(error))

        controls = ttk.Frame(frame)
        controls.pack(fill='x', pady=12)
        for title, action in (('Entrada', lambda: movimiento(1)), ('Salida', lambda: movimiento(-1)),
                              ('Agregar producto', self.mostrar_agregar_productos), ('Exportar CSV', exportar),
                              ('Volver', self.menu_principal)):
            ttk.Button(controls, text=title, command=action).pack(side='left', padx=4)

    def mostrar_agregar_productos(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        frame = ttk.Frame(self.root, padding=30)
        frame.pack(expand=True, fill='both')
        ttk.Label(frame, text='Agregar producto', font=('Segoe UI', 22, 'bold')).pack(anchor='w')
        form = ttk.Frame(frame)
        form.pack(anchor='w', pady=12)
        fields = {}
        for row, title in enumerate(('Nombre', 'Cantidad', 'Costo', 'Precio', 'Mínimo')):
            ttk.Label(form, text=title).grid(row=row, column=0, padx=(0, 15), pady=5, sticky='w')
            field = ttk.Entry(form, width=35)
            field.grid(row=row, column=1, pady=5, sticky='w')
            if row:
                field.insert(0, '0')
            fields[title] = field

        def guardar():
            try:
                self.agregar_producto(fields['Nombre'].get(), int(fields['Cantidad'].get()),
                                      float(fields['Costo'].get().replace(',', '.')),
                                      float(fields['Precio'].get().replace(',', '.')), int(fields['Mínimo'].get()))
            except (ValueError, sqlite3.Error) as error:
                messagebox.showerror('Agregar producto', str(error))
            else:
                self.mostrar_inventario()

        ttk.Button(form, text='Guardar', command=guardar).grid(row=5, column=0, pady=14, sticky='w')
        ttk.Button(form, text='Volver al menú', command=self.menu_principal).grid(row=5, column=1, pady=14, sticky='w')
        fields['Nombre'].focus_set()

if __name__ == "__main__":
    root = tk.Tk()
    app = InventarioApp(root)
    root.mainloop()

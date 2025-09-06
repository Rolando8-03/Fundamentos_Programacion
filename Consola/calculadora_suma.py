import tkinter as tk
from tkinter import ttk

# Crear la ventana principal
root = tk.Tk()
root.title("Calculadora de Suma")
root.geometry("300x200")

# Función para realizar la suma
def sumar():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        resultado = num1 + num2
        label_resultado.config(text=f"Resultado: {resultado}")
    except ValueError:
        label_resultado.config(text="Ingrese números válidos")

# Widgets de la interfaz
label_num1 = ttk.Label(root, text="Número 1:")
label_num1.pack(pady=(20, 5))

entry_num1 = ttk.Entry(root)
entry_num1.pack()

label_num2 = ttk.Label(root, text="Número 2:")
label_num2.pack(pady=(10, 5))

entry_num2 = ttk.Entry(root)
entry_num2.pack()

btn_sumar = ttk.Button(root, text="Sumar", command=sumar)
btn_sumar.pack(pady=15)

label_resultado = ttk.Label(root, text="Resultado:")
label_resultado.pack()

# Iniciar el bucle de la aplicación
root.mainloop()
import os

# Nombres para categorías y sucursales
categorias = ["Categoría 1", "Categoría 2", "Categoría 3"]
sucursales = ["Sucursal A", "Sucursal B", "Sucursal C", "Sucursal D"]

# Matriz 3x4 para almacenar cantidades
inventario = []

print("REGISTRO DE INVENTARIO DEL ALMACÉN\n")

# Ingreso de datos
for i in range(3):
    fila = []
    print(f"Ingrese las cantidades para {categorias[i]}:")
    for j in range(4):
        while True:
            try:
                cantidad = int(input(f"  Cantidad en {sucursales[j]}: "))
                if cantidad < 0:
                    print("No se aceptan valores negativos")
                    continue
                break
            except ValueError:
                print("Ingresa un número válido")
        fila.append(cantidad)
    inventario.append(fila)

os.system("cls")

# Mostrar matriz
print("INVENTARIO REGISTRADO (categorías x sucursales):")
for i in range(3):
    print(f"{categorias[i]}: {inventario[i]}")

# Total por categoría (suma horizontal)
print("\nTOTAL DE PRODUCTOS POR CATEGORÍA:")
for i in range(3):
    total_categoria = sum(inventario[i])
    print(f"{categorias[i]}: {total_categoria}")

# Total por sucursal (suma vertical)
totales_sucursal = [sum(inventario[i][j] for i in range(3)) for j in range(4)]

# Encontrar sucursal con mayor inventario
mayor_inventario = max(totales_sucursal)
indice_mayor = totales_sucursal.index(mayor_inventario)

print(f"\nLa sucursal con mayor inventario acumulado es: {sucursales[indice_mayor]} con {mayor_inventario} productos.")

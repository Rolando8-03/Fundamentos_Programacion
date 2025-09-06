producto_objetivo = input("Producto a analizar: ").lower()
total_ingresos = 0.0
total_unidades = 0

with open("ventas.csv", "r", encoding="utf-8") as archivo:
    for linea in archivo:
        fecha, producto, cantidad, precio = linea.strip().split(",")
        if producto.lower() == producto_objetivo:
            total_unidades += int(cantidad)
            total_ingresos += int(cantidad) * float(precio)

print(f"Producto: {producto_objetivo}")
print(f"Unidades vendidas: {total_unidades}")
print(f"Ingresos totales: ${total_ingresos:.2f}")

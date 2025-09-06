# Datos de sucursales y meses
sucursales = ["ABSA 1", "ABSA 2", "ABSA 3", "ABSA 4"]
meses = ["Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]

# Ventas por sucursal y mes (matriz 4x6)
ventas = [
    [50000, 60000, 65000, 62000, 78000, 95000],  # ABSA 1
    [89000, 90000, 98000, 80000, 85000, 90000],  # ABSA 2
    [65000, 72000, 85000, 72000, 83000, 98000],  # ABSA 3
    [92000, 88000, 90000, 76000, 82000, 93000],  # ABSA 4
]

# a. Venta total por todas las tiendas
venta_total = sum(sum(fila) for fila in ventas)

# b. Venta total por tienda
ventas_por_tienda = [sum(fila) for fila in ventas]

# c. Tienda que más vendió
max_venta = max(ventas_por_tienda)
indice_max = ventas_por_tienda.index(max_venta)
tienda_max = sucursales[indice_max]

# d. Tienda que menos vendió
min_venta = min(ventas_por_tienda)
indice_min = ventas_por_tienda.index(min_venta)
tienda_min = sucursales[indice_min]

# Mostrar resultados
print(f"Venta total por todas las tiendas: ${venta_total:,}")
print("\nVenta total por tienda:")
for i, tienda in enumerate(sucursales):
    print(f"  {tienda}: ${ventas_por_tienda[i]:,}")

print(f"\nLa tienda que más vendió en los 6 meses fue {tienda_max} con ${max_venta:,}")
print(f"La tienda que menos vendió fue {tienda_min} con ${min_venta:,}")

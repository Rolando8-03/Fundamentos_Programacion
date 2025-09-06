def ingresar_ventas():
    vendedores = 3
    zonas = 4
    ventas = []

    print("Ingrese las ventas de computadores por cada vendedor y zona:\n")
    for v in range(vendedores):
        fila = []
        print(f"Vendedor {v+1}:")
        for z in range(zonas):
            while True:
                try:
                    val = int(input(f"  Ventas en zona {z+1}: "))
                    if val < 0:
                        print("No se aceptan números negativos. Intente de nuevo.")
                        continue
                    fila.append(val)
                    break
                except ValueError:
                    print("Por favor ingrese un número entero válido.")
        ventas.append(fila)
        print()  # línea en blanco

    return ventas

def mostrar_matriz(matriz):
    print("Matriz de ventas (vendedores x zonas):")
    for i, fila in enumerate(matriz):
        print(f"Vendedor {i+1}: {fila}")
    print()

def analizar_ventas(ventas):
    # a. Zona con más ventas (sumar por columna)
    total_por_zona = [sum(ventas[fila][col] for fila in range(len(ventas))) for col in range(len(ventas[0]))]
    zona_mas_ventas = total_por_zona.index(max(total_por_zona)) + 1

    # b. Vendedor que menos vendió (sumar por fila)
    total_por_vendedor = [sum(fila) for fila in ventas]
    vendedor_menos_ventas = total_por_vendedor.index(min(total_por_vendedor)) + 1

    # c. Total de computadores vendidos
    total_ventas = sum(total_por_vendedor)

    print(f"a) La zona con más computadores vendidos es la zona {zona_mas_ventas} con {max(total_por_zona)} ventas.")
    print(f"b) El vendedor que menos computadores vendió es el vendedor {vendedor_menos_ventas} con {min(total_por_vendedor)} ventas.")
    print(f"c) La cantidad total de computadores vendidos por todos los vendedores en todas las zonas es {total_ventas}.")

# Programa principal
ventas = ingresar_ventas()
mostrar_matriz(ventas)
analizar_ventas(ventas)


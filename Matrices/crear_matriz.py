def pedir_dimensiones():
    while True:
        try:
            n = int(input("Ingrese el número de filas (1-9): "))
            m = int(input("Ingrese el número de columnas (1-9): "))
            if 1 <= n < 10 and 1 <= m < 10:
                return n, m
            else:
                print("Error: Ambos valores deben estar entre 1 y 9.")
        except ValueError:
            print("Error: Ingrese valores enteros válidos.")

def ingresar_matriz(n, m):
    matriz = []
    print(f"\nIngrese los valores de la matriz {n}x{m}:")
    for i in range(n):
        fila = []
        for j in range(m):
            while True:
                try:
                    val = int(input(f"Elemento [{i}][{j}]: "))
                    fila.append(val)
                    break
                except ValueError:
                    print("Error: Ingrese un número entero válido.")
        matriz.append(fila)
    return matriz

def suma_filas(matriz):
    print("\nSuma de valores por fila:")
    for i, fila in enumerate(matriz):
        suma = sum(fila)
        print(f"Fila {i}: {suma}")

def promedio_columnas(matriz):
    n = len(matriz)
    m = len(matriz[0]) if n > 0 else 0
    print("\nPromedio de valores por columna:")
    for j in range(m):
        suma_col = sum(matriz[i][j] for i in range(n))
        promedio = suma_col / n
        print(f"Columna {j}: {promedio:.2f}")

def mayor_valor(matriz):
    mayor = matriz[0][0]
    fila_mayor = 0
    col_mayor = 0
    for i, fila in enumerate(matriz):
        for j, val in enumerate(fila):
            if val > mayor:
                mayor = val
                fila_mayor = i
                col_mayor = j
    print(f"\nMayor valor almacenado: {mayor} en la fila {fila_mayor}, columna {col_mayor}")

# Programa principal
n, m = pedir_dimensiones()
matriz = ingresar_matriz(n, m)
suma_filas(matriz)
promedio_columnas(matriz)
mayor_valor(matriz)

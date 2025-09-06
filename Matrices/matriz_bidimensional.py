matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Dimensiones de la matriz
filas = len(matriz)
columnas = len(matriz[0]) if filas > 0 else 0

# Linealización por columnas
linealizado = []

for col in range(columnas):
    for fila in range(filas):
        linealizado.append(matriz[fila][col])

# Mostrar resultado
print("Matriz original:")
for fila in matriz:
    print(fila)

print("\nVector linealizado por columnas:")
print(linealizado)

# Crear matriz 5x15 inicializada con ceros
marco = [[0 for _ in range(15)] for _ in range(5)]

# Asignar 1 a los bordes (primera y última fila, primera y última columna)
for i in range(5):
    for j in range(15):
        if i == 0 or i == 4 or j == 0 or j == 14:
            marco[i][j] = 1

# Mostrar la matriz
print("Matriz 'marco' 5x15 con borde 1 y resto 0:")
for fila in marco:
    print(fila)

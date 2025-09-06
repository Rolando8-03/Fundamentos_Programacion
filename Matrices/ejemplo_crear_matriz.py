# Crear matriz 5x5 inicializada con ceros
diagonal = [[0 for _ in range(5)] for _ in range(5)]

# Asignar 1 a los elementos de la diagonal principal
for i in range(5):
    diagonal[i][i] = 1

# Mostrar la matriz
print("Matriz 'diagonal' 5x5:")
for fila in diagonal:
    print(fila)

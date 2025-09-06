#Serie de Fibonacci hasta un límite
print("Bienvenido")
#Solicita al usuario un número n
while True:
    try:
        n = int(input("¿Cuántos números de la serie de Fibonacci deseas generar? "))
        if n <= 0:
            print("Debe ser un número entero positivo. Intenta de nuevo.")
        else:
            break
    except ValueError:
        print("Error: Ingresa un número entero válido.")

#Inicializar los dos primeros términos
a, b = 0, 1

#Generar la serie usando un bucle for
print("Serie de Fibonacci:")
for i in range(n):
    print(a, end=" ")
    #Calcular el siguiente término
    a, b = b, a + b

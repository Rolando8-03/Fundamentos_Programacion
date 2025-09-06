# Suma de números hasta alcanzar un límite
print("Bienvenido")

suma = 0
numeros = []

# Bucle hasta que la suma supere 100
while suma <= 100:
    try:
        num = float(input("Ingrese un número: "))
        numeros.append(num)
        suma += num
    except ValueError:
        print("Error: Ingrese un número válido.")

# Mostrar resultado final
print(f"La suma total es {suma}")
print(f"Números ingresados: {numeros}")
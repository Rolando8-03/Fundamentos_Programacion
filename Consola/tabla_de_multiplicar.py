#Tabla de multiplicar de un número
print("Bienvenido")

#Ingresar y analizar el número
while True: 
    try:
        num=int(input("Escriba un número entero positivo: "))
        if num < 0:
            print("No se aceptan números negativos")
        else:
            break
    except ValueError:
        print("Error: Valor no válido")

#Bucle para la tabla de multiplicar
for i in range(1,11):
    print(f"{num} x {i} = {num*i}")
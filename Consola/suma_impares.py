#Suma de los números impares del 1 al 100
print("Bienvenido")

#Inicializar variables
contador = 1
suma = 0

#Bucle mientras
while contador <= 100:
    if contador % 2 != 0:
        suma += contador
    contador +=1

#Escribir el resultado
print("La suma de los números impares del 1 al 100 es de",suma)
#Contador regresivo
print("Bienvenido")

#Solicitar al usuario un número positivo y analizar errores
while True: 
    try:
        num=int(input("Escriba un número entero positivo: "))
        if num < 0:
            print("No se aceptan números negativos")
        else:
            break
    except ValueError:
        print("Error: Valor no válido")

#Bucle para el conteo regresivo
i=0
num +=1
print("Conteo Regresivo: ")
for i in range(num):
    num -=1
    print(num)
#Adivinar un número
print("Bienvenido")

#Generar el número aleatorio
import random
num=random.randint(1,100)

#Ciclo mientras para adivinar el número
while True:
    try:
        num1=int(input("Escriba un número entre 1 y 100: "))
        if num1 <= 0 or num1>100:
            print("El rango es entre 1 y 100. Vuelva a intentar")
            continue
        if num>num1:
            print("Mayor")
        elif num<num1:
            print("Menor")
        else:
            print("Ganaste")
            break
    except ValueError:
        print("Error: Valor no válido")
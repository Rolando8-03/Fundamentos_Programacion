#Importar librería
from datetime import datetime

#Menú interactivo
print("Bienvenido")

#Interfaz del menú
print("Elija una de las siguientes opciones:")
print("1. Saludo")
print("2. Fecha actual")
print("3. Salir")

#Ingresar número, corregir posibles errores y ciclo de la elección
while True: 
    try:
        OP=int(input("\nIngrese la opción deseada: "))
        if OP <= 0:
            print("No se aceptan números negativos ni 0 como opción")
        elif OP > 3:
            print("Esa no es una opción")
        elif OP == 1:
            print("Hola mucho gusto, es un placer saludarte el día de hoy")
            continue
        elif OP == 2:
            hoy=datetime.today()
            hoy1=hoy.strftime("%d/%m/%Y")
            print("Hoy es",hoy1)
            continue
        else:
            print("Muchas gracias. Este programa ha finalizado")
            break
    except ValueError:
        print("Error: Valor no válido")


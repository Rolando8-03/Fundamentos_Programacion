#Verificación de validez de una fecha
print("Bienvenido")
from datetime import datetime
while True:
    fecha = input("Ingrese la fecha (DD/MM/AAAA): ")
    try:
        hola = datetime.strptime(fecha, "%d/%m/%Y")
        print("La fecha existe")
        break
    except ValueError as fecha:
        if "does not match format" in str(fecha):
            print("El formato no coincide")
        else:
            print("Error: La fecha no existe")
            break
from datetime import datetime

# Pedir al usuario que ingrese su fecha de nacimiento
fecha_nacimiento_str = input("Ingrese su fecha de nacimiento (DD/MM/AAAA): ")

try:
    # Convertir la cadena en objeto datetime
    fecha_nacimiento = datetime.strptime(fecha_nacimiento_str, "%d/%m/%Y")
    
    # Obtener la fecha actual
    hoy = datetime.today()
    
    # Calcular la edad
    edad = hoy.year - fecha_nacimiento.year
    
    # Ajustar si todavía no ha cumplido años este año
    if (hoy.month, hoy.day) < (fecha_nacimiento.month, fecha_nacimiento.day):
        edad -= 1

    print("Tienes", edad, "años.")
except ValueError:
    print("Formato de fecha incorrecto. Usa DD/MM/AAAA.")
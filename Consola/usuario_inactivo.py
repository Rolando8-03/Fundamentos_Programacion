#Detectar si un usuario está inactivo por más de 30 días
print("Bienvenido")
from datetime import datetime, timedelta
try:
    fecha=input("Ingrese la fecha de último inicio de sesión (DD/MM/AAAA): ")
    hola=datetime.strptime(fecha, "%d/%m/%Y")
    hoy=datetime.today()
    x=hoy-hola
    if (x.days)>30:
        print("Cuenta inactiva")
    else:
     print("Cuenta activa")
except ValueError:
    print("Pon una fecha válida")

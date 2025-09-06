#Notificación de velocidad peligrosa en carretera
print("Bienvenido")
num=float(input("Ingrese la velocidad en km/h: "))
if num==0:
    print("No estás manejando")
if num>=120:
    print("¡Reduzca la velocidad!")
if num<120 and num>0:
    print("¡Siga manejando con cuidado!")
if num<0:
    print("No existe la velocidad negativa")

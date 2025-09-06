#Evaluar si un estudiante aprueba o reprueba
print("Bienvenido")
while True:
    try: 
        num=int(input("Ingresa tu calificación: "))
        if num>=0:
            break
        else:
            print("No puedes escribir una calificación negativa")
    except ValueError:
        print("Error: Ingresa una calificación válida")
if num>=70:
    print("APROBADO")
else:
    print("REPROBADO")
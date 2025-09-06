print("Bienvenido")
num1=int(input("Escribe la nota de tu tarea: "))
if num1>30:
    print("No puedes obtener más de 30 en tu tarea")
    exit()
if num1<0:
    print("No existen las calificaciones negativas")
    exit()
num2=int(input("Escribe la nota de tu examen parcial: "))
if num2>30:
    print("No puedes obtener más de 30 en tu examen parcial")
    exit()
if num2<0:
    print("No existen las calificaciones negativas")
    exit()
num3=int(input("Escriba la nota de tu examen final: "))
if num3>40:
    print("No puedes obtener más de 40 en tu examen final")
    exit()
if num3<0:
    print("No existen las calificaciones negativas")
    exit()
num4=num1+num2+num3
print("Tu calificación final es:",num4)

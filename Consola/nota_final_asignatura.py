print("Bienvenido")
print("Cálculo de la nota final de una asignatura")
try:
    hola=str(input("Nombre de la asignatura: "))
    num1=int(input("Ingrese la nota del primer parcial: "))
    if num1<0 or num1>100:
        print("El rango de la nota es entre 0 y 100")
        exit()
    num2=int(input("Ingrese la nota del segundo parcial: "))
    if num2<0 or num2>100:
        print("El rango de la nota es entre 0 y 100")
        exit()
    num3=int(input("Ingrese la nota del tercer parcial: "))
    if num3<0 or num3>100:
        print("El rango de la nota es entre 0 y 100")
        exit()
    num4=round((num1+num2+num3)/3)
    print("\n---Resumen Académico---")
    hola1=hola.capitalize()
    print("Nombre de la asignatura:",hola1)
    print("Calificación obtenida en el primer parcial:",num1)
    print("Calificación obtenida en el segundo parcial:",num2)
    print("Calificación obtenida en el tercer parcial:",num3)
    print("Nota final de la asignatura: ",num4)
except ValueError:
    print("Ingresa un número entero válido")

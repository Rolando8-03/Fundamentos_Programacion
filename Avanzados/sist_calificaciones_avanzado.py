from openpyxl import Workbook
from openpyxl.styles import Font 
import os

#Registro de calificaciones
#Ingresar calificaciones de X estudiantes (de 0 a 100)
#Mostrar el promedio, la calificación más alta y más baja y cuántos aprobaron (=>70)

print("\nBienvenido al control de calificaciones")

#Datos generales (se valida si hay algún dígito o se deja en blanco el campo)
def datos_generales():
    print("\nDATOS GENERALES")

    while True:
        nombre_escuela = str(input("Ingrese el nombre de la universidad: "))
        nombre_escuela_cap = nombre_escuela.lower().title()
        if any(num.isdigit() for num in nombre_escuela_cap):
            print("No se aceptan dígitos en este campo")
            continue
        elif nombre_escuela_cap.strip() == "":
            print("No dejes el campo vacío porfavor")
            continue
        elif not nombre_escuela_cap.replace(" ", "").isalpha():
            print("Solo se permiten letras y espacios")
            continue
        else:
            break

    while True:    
        nombre_docente = str(input("Ingrese su nombre: "))
        nombre_docente_cap = nombre_docente.lower().title()
        if any(num1.isdigit() for num1 in nombre_docente_cap):
            print("No se aceptan dígitos en este campo")
            continue
        elif nombre_docente_cap.strip() == "":
            print("No dejes el campo vacío porfavor")
            continue
        elif not nombre_docente_cap.replace(" ", "").isalpha():
            print("Solo se permiten letras y espacios")
            continue
        else:
            break
    
    while True:
        nombre_asignatura = str(input("Ingrese el nombre de la asignatura impartida: "))
        nombre_asignatura_cap = nombre_asignatura.lower().title()
        if nombre_asignatura_cap.strip() == "":
            print("No dejes el campo vacío porfavor")
            continue
        elif not nombre_asignatura_cap.replace(" ", "").isalpha():
            print("Solo se permiten carácteres y espacios")
            continue
        else:
            break
    
    while True:
        try:
            grupo = int(input("Ingrese el grupo impartido: "))
            if grupo <= 0:
                print("No puedes ingresar ese número")
                continue
            else:
                break
        except ValueError:
            print("Error: Valor no válido")
            continue
    return nombre_escuela_cap, nombre_docente_cap, nombre_asignatura_cap, grupo

#Datos de la función
nombre_escuela_cap, nombre_docente_cap, nombre_asignatura_cap, grupo = datos_generales()

#Creación de listas
nombres_estudiantes = []
apellidos_estudiantes = []
calificaciones = []
aprobados = []
reprobados = []

#Ingreso de la cantidad de estudiantes
print("\nCALIFICACIONES")
while True:
    try:
        cantidad_estudiantes = int(input(f"Ingrese la cantidad de estudiantes que toman la clase de {nombre_asignatura_cap}, Grupo {grupo}: "))
        if cantidad_estudiantes < 0:
            print("No puedes ingresar números negativos")
            continue
        elif cantidad_estudiantes == 0:
            print("¿No tiene a ningún estudiante en su clase?")
            print("Porfavor ingrese una cantidad válida")
            continue
        else: 
            break
    except ValueError:
        print("Error: Valor no válido")
        continue

#Ingreso de calificaciones, nombres de estudiantes y validaciones
for i in range (cantidad_estudiantes):

    while True:
        nombre = str(input(f"\nIngrese el primer nombre del estudiante {i+1}: ")).strip()
        if nombre == "":
            print("No dejes el campo vacío por favor")
            continue
        if " " in nombre:
            print("Solo se permite una palabra")
            continue
        if any(char.isdigit() for char in nombre):
            print("No se aceptan dígitos en este campo")
            continue
        if not nombre.isalpha():
            print("Solo se permiten letras")
            continue
        else:
            nombre_cap = nombre.capitalize()
            break

    while True:
        apellido = str(input(f"Ingrese el primer apellido del estudiante {i+1}: ")).strip()
        if apellido == "":
            print("No dejes el campo vacío por favor")
            continue
        if " " in apellido:
            print("Solo se permite una palabra")
            continue
        if any(char.isdigit() for char in apellido):
            print("No se aceptan dígitos en este campo")
            continue
        if not apellido.isalpha():
            print("Solo se permiten letras")
            continue
        else:
            apellido_cap = apellido.capitalize()
            break
    
    while True: 
        try: 
            calificacion = int(input(f"Ingrese la calificación de {nombre_cap} {apellido_cap}: "))
            if calificacion < 0:
                print("El mínimo de calificación es 0. Vuelva a intentarlo")
                continue
            elif calificacion > 100:
                print("El máximo de calificación es 100. Vuelva a intentarlo")
                continue
            else: 
                break
        except ValueError:
            print("Error: Valor no válido")
            continue
    
    #Agregar a una lista los elementos
    nombres_estudiantes.append(nombre_cap)
    apellidos_estudiantes.append(apellido_cap)
    calificaciones.append(calificacion)

#Menú de calificaciones
def menu_calificaciones():
    print("\nMENÚ DE CALIFICACIONES")
    print("1. Promedio de las calificaciones")
    print("2. Calificación más alta")
    print("3. Calificación más baja")
    print("4. Lista de aprobados")
    print("5. Lista de reprobados")
    print("6. Creación de archivo excel")
    print("7. Reporte final")
    print("8. Salir")

os.system("cls")

while True:
    menu_calificaciones()
    try:
        num = int(input("\nIngrese la opción deseada: "))
        if num == 1:
            suma = sum(calificaciones)
            cantidad = len(calificaciones)
            promedio = round(suma/cantidad,2) 
            print("\n")
            print(f"El promedio de notas de los {cantidad_estudiantes} estudiantes es de {promedio}")
            if promedio > 70:
                print("La mayoría de estudiantes aprobaron")
            else:
                print("La mayoría de estudiantes reprobaron")
            continue
        elif num == 2:
            mayor = calificaciones.index(max(calificaciones))
            print("\n")
            print(f"El estudiante con la calificación más alta es {nombres_estudiantes[mayor]} {apellidos_estudiantes[mayor]} con {calificaciones[mayor]} puntos")
            continue
        elif num == 3:
            menor = calificaciones.index(min(calificaciones))
            print("\n")
            print(f"El estudiante con la calificación más baja es {nombres_estudiantes[menor]} {apellidos_estudiantes[menor]} con {calificaciones[menor]} puntos")
            continue
        elif num == 4:
            aprobados.clear()
            for i in range(len(calificaciones)):
                if calificaciones[i] >= 70:
                    aprobados.append(f"{nombres_estudiantes[i]} {apellidos_estudiantes[i]} - Nota: {calificaciones[i]} puntos")
            if not aprobados:
                print("\nNo hay aprobados")
            else:    
                print("\n---APROBADOS---")
                for estudiante in aprobados:
                    print(estudiante)
            continue
        elif num == 5:
            reprobados.clear()
            for i in range(len(calificaciones)):
                if calificaciones[i] < 70:
                    reprobados.append(f"{nombres_estudiantes[i]} {apellidos_estudiantes[i]} - Nota: {calificaciones[i]} puntos")
            if not reprobados:
                print("\nNo hay reprobados")
            else:    
                print("\n---REPROBADOS---")
                for estudiante in reprobados:
                    print(estudiante)                
            continue
        elif num == 6:
            # Crear un nuevo libro de Excel
            libro = Workbook()
            hoja = libro.active
            hoja.title = "Calificaciones"

            # Escribir encabezados
            hoja["A1"] = "Nombre"
            hoja["B1"] = "Apellido"
            hoja["C1"] = "Calificación"
            hoja["D1"] = "Estado"

            # Aplicar negrita a los encabezados
            negrita = Font(bold=True)
            hoja["A1"].font = negrita
            hoja["B1"].font = negrita
            hoja["C1"].font = negrita
            hoja["D1"].font = negrita

            # Agregar los datos
            for i in range(len(nombres_estudiantes)):
                hoja.cell(row=i+2, column=1, value=nombres_estudiantes[i])  
                hoja.cell(row=i+2, column=2, value=apellidos_estudiantes[i]) 
                hoja.cell(row=i+2, column=3, value=calificaciones[i])        
                estado = "Aprobado" if calificaciones[i] >= 70 else "Reprobado"
                hoja.cell(row=i+2, column=4, value=estado)                   

            # Guardar el archivo
            libro.save("datos.xlsx")
            print("\nArchivo Excel creado con éxito")
        elif num == 7:
            print("\n---REPORTE FINAL---")
            print(f"Universidad: {nombre_escuela_cap}")
            print(f"Docente: {nombre_docente_cap}")
            print(f"Asignatura: {nombre_asignatura_cap}")
            print(f"Grupo: {grupo}")
            print("\nListado de estudiantes:")

            for i in range(len(nombres_estudiantes)):
                estado = "Aprobado" if calificaciones[i] >= 70 else "Reprobado"
                print(f"{i+1}. {nombres_estudiantes[i]} {apellidos_estudiantes[i]} - Nota: {calificaciones[i]} puntos - {estado}")
            continue
        elif num == 8:
            print("\nMuchas gracias!")
            break
        elif num <= 0 or num > 8:
            print("Error: Opción no válida")
            continue
    except ValueError:
        print("Error: Opción no válida")
        continue
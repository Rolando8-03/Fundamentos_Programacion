from openpyxl import Workbook
from openpyxl.styles import Font 
import os
from datetime import datetime
from collections import Counter

#Encuesta de satisfacción
#Ingresar respuestas de X personas (de 1 a 5)
#Mostrar cuántas personas escogieron la puntuación y el porcentaje de satisfacción

print("\nBienvenido al resumen de la encuesta")

#Datos generales (se valida si hay algún dígito o se deja en blanco el campo)
def datos_generales():
    print("\nDATOS GENERALES")

    while True:
        nombre_empresa = str(input("Ingrese el nombre de la empresa que brinda el servicio: "))
        if nombre_empresa.strip() == "":
            print("No dejes el campo vacío porfavor")
            continue
        else:
            break

    while True:
        nombre_encuestador = str(input("Ingrese el nombre del encuestador: "))
        nombre_encuestador_cap = nombre_encuestador.lower().title()
        if any(num.isdigit() for num in nombre_encuestador_cap):
            print("No se aceptan dígitos en este campo")
            continue
        elif nombre_encuestador_cap.strip() == "":
            print("No dejes el campo vacío porfavor")
            continue
        elif not nombre_encuestador_cap.replace(" ", "").isalpha():
            print("Solo se permiten letras y espacios")
            continue
        else:
            break

    while True:
        fecha_str = input("Ingresa la fecha de realización de la encuesta (dd/mm/aaaa): ")
        try:
            fecha = datetime.strptime(fecha_str, "%d/%m/%Y")
            break
        except ValueError:
            print("Formato incorrecto. Usa el formato dd/mm/aaaa")
            continue  

    while True:    
        nombre_servicio = str(input("Ingrese el nombre del servicio prestado: ")).title()
        if nombre_servicio.strip() == "":
            print("No dejes el campo vacío porfavor")
            continue
        else:
            break
    return nombre_empresa, nombre_encuestador_cap, nombre_servicio, fecha

#Datos de la función
nombre_empresa, nombre_encuestador, nombre_servicio, fecha = datos_generales()

#Creación de listas
personas = []
sexo = []
satisfaccion = []

#Ingreso de los resultados de la encuesta
print("\nENCUESTA")
print(f"En esta encuesta se evalúa el nivel de satisfacción del servicio {nombre_servicio} brindado por la empresa {nombre_empresa}")
print("En donde:")
print("1. Totalmente satisfecho")
print("2. Satisfecho")
print("3. Parcialmente satisfecho")
print("4. Insatisfecho")
print("5. Totalmente insatisfecho")

while True:
    try:
        cantidad_encuestados = int(input(f"\nIngrese la cantidad de encuestados: "))
        if cantidad_encuestados <= 0:
            print("Valor no válido. Vuelva a intentarlo por favor.")
            continue
        else: 
            break
    except ValueError:
        print("Error: Valor no válido")
        continue

print("\n---DATOS OBTENIDOS---")
#Ingreso del sexo y nivel de satisfacción de los encuestados
for i in range (cantidad_encuestados):
    i += 1

    while True:
        try:
            sexo1 = str(input(f"Ingrese el sexo (F/M) de la persona {i}: ")).strip().upper()
            if sexo1 == "":
                print("No dejes el campo vacío por favor")
                continue
            elif any(char.isdigit() for char in sexo1):
                print("No se aceptan dígitos en este campo")
                continue
            elif sexo1 not in ("M","F"):
                print("Carácter no válido")
                continue
            else:
                break
        except ValueError:
            print("Error: Valor no válido")
            continue

    while True: 
        try: 
            satisfaccion1 = int(input(f"Ingrese el nivel de satisfacción de la persona {i}: "))
            if satisfaccion1 <= 0 or satisfaccion1 > 5:
                print("Valor fuera del rango")
                continue
            else: 
                break
        except ValueError:
            print("Error: Valor no válido")
            continue

    #Agregar a una lista los elementos
    sexo.append(sexo1)
    personas.append(i)
    satisfaccion.append(satisfaccion1)

#Menú estadístico
def menu_estadistico():
    print("\nMENÚ ESTADÍSTICO")
    print("1. Conteo de las respuestas")
    print("2. Respuesta más escrita")
    print("3. Respuesta menos escrita")
    print("4. Estadística de los encuestados")
    print("5. Porcentaje de satisfacción")
    print("6. Creación de archivo excel")
    print("7. Reporte final")
    print("8. Salir")

os.system("cls")
conteo = Counter(satisfaccion)
conteo1 = satisfaccion.count(1)
conteo2 = satisfaccion.count(2)
conteo3 = satisfaccion.count(3)
conteo4 = satisfaccion.count(4)
conteo5 = satisfaccion.count(5)
conteo6 = sexo.count("F")
conteo7 = sexo.count("M")

while True:
    menu_estadistico()
    try:
        num = int(input("\nIngrese la opción deseada: "))
        if num == 1:
            print(f"\nLa cantidad de personas totalmente satisfechas es de: {conteo1}")
            print(f"La cantidad de personas satisfechas es de: {conteo2}")
            print(f"La cantidad de personas parcialmente satisfechas es de: {conteo3}")
            print(f"La cantidad de personas insatisfechas es de: {conteo4}")
            print(f"La cantidad de personas totalmente insatisfechas es de: {conteo5}")
            continue
        elif num == 2:
            mayor = conteo.most_common(1)[0]
            print(f"\nRespuesta más escrita: {mayor[0]} ({mayor[1]} veces)")
            continue
        elif num == 3:
            menor = conteo.most_common()[-1]
            print(f"\nRespuesta menos escrita: {menor[0]} ({menor[1]} veces)")
            continue
        elif num == 4:
            sexoF = round(conteo6/len(personas)*100,2)
            sexoM = round(conteo7/len(personas)*100,2)
            print(f"\nEl porcentaje de mujeres es de: {sexoF}%")
            print(f"El porcentaje de hombres es de: {sexoM}%")
            continue
        elif num == 5:
            hola1 = round(conteo1/len(personas)*100,2)
            hola2 = round(conteo2/len(personas)*100,2)
            hola3 = round(conteo3/len(personas)*100,2)
            hola4 = round(conteo4/len(personas)*100,2)
            hola5 = round(conteo5/len(personas)*100,2)
            print(f"\nEl porcentaje de personas totalmente satisfechas es de: {hola1}%")
            print(f"El porcentaje de personas satisfechas es de: {hola2}%")
            print(f"El porcentaje de personas parcialmente satisfechas es de: {hola3}%")
            print(f"El porcentaje de personas insatisfechas es de: {hola4}%")
            print(f"El porcentaje de personas totalmente insatisfechas es de: {hola5}%")
            continue
        elif num == 6:
            # Crear un nuevo libro de Excel
            libro = Workbook()
            hoja = libro.active
            hoja.title = "Encuesta"

            # Escribir encabezados
            hoja["A1"] = "Persona"
            hoja["B1"] = "Sexo"
            hoja["C1"] = "Respuesta"

            # Aplicar negrita a los encabezados
            negrita = Font(bold=True)
            hoja["A1"].font = negrita
            hoja["B1"].font = negrita
            hoja["C1"].font = negrita

            # Agregar los datos
            for i in range(len(personas)):
                hoja.cell(row=i+2, column=1, value=personas[i])  
                hoja.cell(row=i+2, column=2, value=sexo[i]) 
                hoja.cell(row=i+2, column=3, value=satisfaccion[i])                        

            # Guardar el archivo
            libro.save("encuesta.xlsx")
            print("\nArchivo Excel creado con éxito")
        elif num == 7:
            print("\n---REPORTE FINAL---")
            print(f"Empresa: {nombre_empresa}")
            print(f"Encuestador: {nombre_encuestador}")
            print(f"Fecha: {fecha}")
            print(f"Servicio: {nombre_servicio}")
            print("\nRespuestas de la encuesta:")

            for i in range(len(personas)):
                print(f"{i+1}. Persona {personas[i]} - Sexo: {sexo[i]} - Nivel de satisfacción: {satisfaccion[i]}")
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
from datetime import datetime
import os

print("\nBienvenido al sistema para realizar tu ejercicio de contabilidad")
print("Primero debes ingresar tus datos personales")

def presentacion():
    while True:
        nombre_completo = input("\nIngresa tu nombre completo: ").lower().title()
        if any(num.isdigit() for num in nombre_completo):
                print("No se aceptan dígitos en este campo")
                continue
        elif nombre_completo.strip() == "":
                print("No dejes el campo vacío porfavor")
                continue
        elif not nombre_completo.replace(" ", "").isalpha():
                print("Solo se permiten letras y espacios")
                continue
        else:
            break  

    while True:
        nombre_universidad = input("\nIngresa el nombre de la universidad: ").lower().title()
        if any(num.isdigit() for num in nombre_universidad):
                print("No se aceptan dígitos en este campo")
                continue
        elif nombre_universidad.strip() == "":
                print("No dejes el campo vacío porfavor")
                continue
        elif not nombre_universidad.replace(" ", "").isalpha():
                print("Solo se permiten letras y espacios")
                continue
        else:
            break  

    while True:
        nombre_profesor = input("\nIngresa el nombre del profesor: ").lower().title()
        if any(num.isdigit() for num in nombre_profesor):
                print("No se aceptan dígitos en este campo")
                continue
        elif nombre_profesor.strip() == "":
                print("No dejes el campo vacío porfavor")
                continue
        elif not nombre_profesor.replace(" ", "").isalpha():
                print("Solo se permiten letras y espacios")
                continue
        else:
            break  

    while True:
        asignatura = input("\nIngresa la asignatura: ").lower().title()
        if nombre_profesor.strip() == "":
                print("No dejes el campo vacío porfavor")
                continue
        elif not nombre_profesor.replace(" ", "").isalpha():
                print("Solo se permiten letras y espacios")
                continue
        else:
            break  

    while True:
        fecha_str = input("\nIntroduce la fecha de entrega (formato DD/MM/AAAA): ")
        try:
            fecha = datetime.strptime(fecha_str, "%d/%m/%Y")
            break
        except ValueError:
            print("Formato incorrecto. Por favor, usa el formato DD/MM/AAAA.")
            continue

    return nombre_profesor, nombre_completo, nombre_universidad, asignatura, fecha

presentacion()

os.system("cls")

def cuentas ():
    sist_perpetuo = [
            {"Codigo": "Efectivo en Caja", "valor": 0.00},
            {"nombre": "Cuentas por Cobrar", "valor": 0.00},
            {"nombre": "Inventario", "valor": 0.00},
            {"nombre": "Equipo de Cómputo (uso interno)", "valor": 0.00},
            {"nombre": "Mobiliario y Equipo de Oficina", "valor": 0.00},
            {"nombre": "Herramientas Tecnológicas", "valor": 0.00},
            {"nombre": "Vehículo de Reparto", "valor": 0.00},
            {"nombre": "Cuenta Bancaria", "valor": 0.00},
            {"nombre": "Depósitos a Plazo Fijo", "valor": 0.00},
            {"nombre": "Licencias de Software", "valor": 0.00},
            {"nombre": "Publicidad Prepagada", "valor": 0.00},
            {"nombre": "Alquiler Pagado por Anticipado", "valor": 0.00},
            {"nombre": "Seguros Pagados por Anticipado", "valor": 0.00},
            {"nombre": "Depósito de Garantía (local)", "valor": 0.00},
            {"nombre": "Mejoras en Local Comercial", "valor": 0.00},
            {"nombre": "Dominio Web y Hosting", "valor": 0.00},
            {"nombre": "Plataforma de Ecommerce", "valor": 0.00}
    ]

    sist_periodico = [
            {"nombre": "Efectivo en Caja", "valor": 0.00},
            {"nombre": "Cuentas por Cobrar", "valor": 0.00},
            {"nombre": "Inventario", "valor": 0.00},
            {"nombre": "Equipo de Cómputo (uso interno)", "valor": 0.00},
            {"nombre": "Mobiliario y Equipo de Oficina", "valor": 0.00},
            {"nombre": "Herramientas Tecnológicas", "valor": 0.00},
            {"nombre": "Vehículo de Reparto", "valor": 0.00},
            {"nombre": "Cuenta Bancaria", "valor": 0.00},
            {"nombre": "Depósitos a Plazo Fijo", "valor": 0.00},
            {"nombre": "Licencias de Software", "valor": 0.00},
            {"nombre": "Publicidad Prepagada", "valor": 0.00},
            {"nombre": "Alquiler Pagado por Anticipado", "valor": 0.00},
            {"nombre": "Seguros Pagados por Anticipado", "valor": 0.00},
            {"nombre": "Depósito de Garantía (local)", "valor": 0.00},
            {"nombre": "Mejoras en Local Comercial", "valor": 0.00},
            {"nombre": "Dominio Web y Hosting", "valor": 0.00},
            {"nombre": "Plataforma de Ecommerce", "valor": 0.00}
        ]
      
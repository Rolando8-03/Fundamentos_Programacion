print("Bienvenido")
num1=int(input("Escriba su año de nacimiento: "))
num2= int(2025-num1)
if num1 < 0:
    print("No puedes escribir un año negativo")
    exit()
print("Su edad actual al año 2025 es:", num2)
print("Bienvenido")
try:
    while True:
        x=int(input("Ingresa tu edad: "))
        if x>=18:
            print("Puedes votar")
            break
        if x>=0 and x<18:
            print("No puedes votar")
            break
        if x<0:
            print("No puedes escribir una edad negativa")
except ValueError:
    print("No existen las edades parciales o los caracteres en un número")
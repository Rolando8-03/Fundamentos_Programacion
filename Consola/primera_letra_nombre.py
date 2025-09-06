print("Bienvenido")
hola=str(input("Escriba su nombre: "))
if any(str.isdigit() for str in hola):
    print("No puedes escribir números en tu nombre")
    exit()
hola3=hola.capitalize()
hola1=str(input("Escriba su apellido: "))
if any(str.isdigit() for str in hola1):
    print("No puedes escribir números en tu apellido")
    exit()
hola4=hola1.title()
hola2=hola3[0]
print("Apodo:",hola2+". "+hola4)
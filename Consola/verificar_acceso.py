#Verificación de inicio de sesión
print("Bienvenido")
hola=str(input("Ingresa tu nombre de usuario: "))
hola1=str(input("Ingresa tu clave: "))
if hola=="admin" and hola1=="1234admin":
    print("ACCESO PERMITIDO")
else:
    print("ACCESO DENEGADO")
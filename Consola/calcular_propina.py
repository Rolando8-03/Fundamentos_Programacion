#Cálculo de propina según satisfacción
print("Bienvenido")
while True:
    try:
        num=float(input("Ingrese el monto total: $"))
        if num>0:
            break
        else:
            print("Escribe un número válido")
    except ValueError:
        print("No se admiten caracteres")
while True:
    try:
        hola=str(input("¿Cuál fue su nivel de satisfacción?(bueno/malo): "))
        if hola=="bueno" or hola=="malo":
            break
        else:
            print("Ingresa una frase válida (bueno/malo)")
    except ValueError:
        print("No se admiten números")
if hola=="bueno":
    num1=round((num+(num*0.15)),2)
    print("Su total a pagar más propina es de: $",num1)
if hola=="malo":
    num2=round((num+(num*0.05)),2)
    print("Su total a pagar más propina es de: $",num2)   

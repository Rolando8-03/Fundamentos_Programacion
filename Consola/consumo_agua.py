#Cálculo del consumo de agua por persona
print("Bienvenido")
print("Cálculo del consumo de agua por persona")
while True:
    hola=float(input("Ingrese el total de litros de agua consumidos en un mes en su casa: "))
    if hola>0:
        break
    else:
        if hola==0:
            print("¿No consumes agua en tu casa?")
            print("Escribe un consumo de agua válido")
        if hola<0:
            print("No puedes escribir un consumo negativo")
            print("Escribe un consumo de agua válido")
try:
    while True:
        hola1=int(input("Ingrese la cantidad de personas que viven en su casa: "))
        if hola1>0:
            break
        else:
            if hola1==0:
                print("¿No vive nadie en su casa?")
                print("Ponga un número de personas válido") 
            if hola1<0:
                print("No existen las personas negativas")
                print("Ponga un número de personas válido") 
except ValueError:
    print("No existen las personas parciales")
hola2=round(hola/hola1,2)
hola3=round(hola2/30,2)
hola4=round(hola/30,2)
print("\n---RESUMEN---")
print("El total de agua consumida en el mes fue de",hola, "litros")
print("La cantidad de personas en la casa es de",hola2)
print("El consumo mensual de agua por persona es de",hola2,"litros")
print("El consumo diario de agua es de", hola4, "litros")
print("El consumo diario de agua por persona es de", hola3,"litros")
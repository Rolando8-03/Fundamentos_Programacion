#Cálculo del consumo de combustible
print("Bienvenido")
num1=float(input("Ingrese la distancia recorrida en kilómetros: "))
if num1<0 :
    print("No existen las distancias negativas")
    exit()
if num1 == 0 : 
    print("Ingrese una distancia mayor de 0")
    exit()
num2=float(input("Ingrese la cantidad de litros consumidos: "))
if num2<0 :
    print("No puedes escribir esa cantidad de forma negativa")
    exit()
if num2 == 0 : 
    print("No puedes recorrer sin gastar combustible")
    exit()
rendimiento=round(num1/num2,2)
num3=float(input("Ingrese el precio del litro de combustible: $"))
if num3<0 :
    print("No existen los precios negativos")
    exit()
if num3 == 0 : 
    print("El combustible no es gratis")
    exit()
gasto=round(num2*num3,2)
print("\n---RESUMEN---")
print("La distancia recorrida fue de " f"{num1} metros")
print("Los litros consumidos en la distancia recorrida fue de ",num2 )
print("El precio por litro fue de $",num3 )
print("La distancia recorrida fue de " f"{rendimiento} km/l")
print("El gasto total en combustible del vehículo fue de $",gasto)

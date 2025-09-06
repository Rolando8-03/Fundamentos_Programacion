#Promedio de calificaciones
print("Bienvenido")

#Inicializar variables
contador=0
suma=0
lista=[]

#Ciclo para pedir una cantidad indeterminada de calificaciones
while True:
    try:
        num=int(input(f"Escribe tu calificación para la clase {contador+1} (o escribe -1 para terminar): "))
        if num<-1 or num>100:
            print("Error: Rango no válido. Vuelve a intentarlo")
            continue
        elif num==-1:
            break
        lista.append(num)
        contador+=1
    except ValueError:
        print("Error: Valor no válido")

#Verificar si se ingresaron calificaciones
if contador >0:
    #Cálculo del promedio
    suma=sum(lista)
    nota_final=round(suma/contador,2)

    #Escribir los resultados
    print("\n---Resumen Académico---")
    print("Total de clases ingresadas:",contador)
    print("Suma de las calificaciones:",suma)
    print("El promedio final es de:",nota_final)
else:
    print("No se ingresaron calificaciones")
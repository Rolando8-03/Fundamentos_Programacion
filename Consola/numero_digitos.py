#Número de dígitos
print("Bienvenido")

#Ingresar y analizar el número
while True: 
    try:
        num=int(input("Escriba un número entero positivo: "))
        if num < 0:
            print("No se aceptan números negativos")
        else:
            break
    except ValueError:
        print("Error: Valor no válido")
if num ==0:
    conteo=1
    numero=0
else:
    #Inicializar variable
    conteo=0    
    numero=num

    #Ciclo mientras
    while num>0:
        num=num//10
        conteo+=1

#Escribir los dígitos
print(f"El número {numero} tiene {conteo} dígitos")
print("Bienvenido")
num1=int(input("Escriba su edad hasta la fecha: "))
if num1<0:
    print("No existen la edad negativa")
    exit()
num2=int((220-num1)/10)
print("El número de pulsaciones que usted debe de tener por 10 segundos de ejercicio es de: ", num2)
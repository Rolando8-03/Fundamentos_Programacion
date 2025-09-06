print("Bienvenido")
print("Recibió una cantidad de $10,000,000 del banco")
print("El banco tiene una tasa del 27% anual")
num1=int(input("Ingrese la cantidad de años en la que pagará el préstamo: "))
num2=round(10000000*num1*0.27,2)
if num1<0:
    print("No existen los años negativos")
    exit()
print("El banco le cobrará la cantidad de intereses de: $", num2)
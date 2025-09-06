#Contar números pares hasta un límite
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

#Bucle mientras
hola=0
mylist=[]
while hola <= num:
    if hola%2==0:
        mylist.append(hola)
    hola+=1
numero_de_elementos=len(mylist)

#Escribir el resultado
print(f"Los números pares desde 0 hasta {num} son: {mylist}")
print(f"El total de números pares desde 0 hasta {num} es {numero_de_elementos}")
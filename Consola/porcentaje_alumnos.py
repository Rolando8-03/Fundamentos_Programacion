print("Bienvenido")
num1=int(input("Ingrese la cantidad total de estudiantes del aula: "))
if num1<0:
    print("No existen los estudiantes negativos")
    exit()
num2=int(input("Ingrese la cantidad de mujeres en el aula: "))
if num2<0:
    print("No existen los estudiantes negativos")
    exit()
num3=int(input("Ingrese la cantidad de hombres en el aula: "))
if num3<0:
    print("No existen los estudiantes negativos")
    exit()
if num2+num3!=num1:
    print("La cantidad de estudiantes no coincide")
else:
    num4=round(num2/num1*100,2)
    num5=round(num3/num1*100,2)
    print("El porcentaje de mujeres en el aula es de:", num4)
    print("El porcentaje de hombres en el aula es de:", num5)
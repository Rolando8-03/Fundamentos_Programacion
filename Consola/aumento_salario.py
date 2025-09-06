print("Bienvenido")
num1=float(input("Escriba su salario: $"))
if num1<0:
    print("No existe el salario negativo")
    exit()
num2=round(float(num1+num1*0.25), 2)
print("Su nuevo salario más el aumento del 25% es de: $",num2)
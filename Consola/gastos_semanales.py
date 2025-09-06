#Gastos semanales de un grupo de estudiantes
print("Control de gastos semanales de un grupo de estudiantes de primer año de UAM")
contador=0
lista=[]
for i in range(1,5):
    contador+=1
    for i in range(1,8):
        print(f"Ingrese cuánto fue el gasto del día {i} de la semana {contador}")
        while True:
            try:
                num=float(input("C$"))
                if num<=0:
                    print("Error: Valor no Válido")
                    print(f"Ingrese cuánto fue el gasto del día {i} de la semana {contador}")
                    continue
                else:
                    break
            except ValueError:
                print("Error Valor no Válido")
                print(f"Ingrese cuánto fue el gasto del día {i} de la semana {contador}")
                continue
        lista.append(num)
print("\nResumen de gastos por semana:")
for i in range(4):
    inicio = i * 7
    fin = inicio + 7
    total_semana = sum(lista[inicio:fin])
    print(f"Gasto total de la semana {i + 1}: C${total_semana:.2f}")
gasto_total_mes = sum(lista)
print(f"\nGasto total del mes: C${gasto_total_mes:.2f}")


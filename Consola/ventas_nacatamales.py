total_mensual = 0

for domingo in range(1, 5):
    print(f"\nDomingo #{domingo}")
    total_domingo = 0
    while True:
        try:
            clientes = int(input("Cantidad de clientes: "))
            if clientes < 0:
                raise ValueError
            break
        except ValueError:
            print("Ingrese un número válido (mayor o igual a 0).")
    for cliente in range(1, clientes + 1):
        while True:
            try:
                cantidad = int(input(f"Cliente #{cliente} - Nacatamales comprados: "))
                if cantidad < 0:
                    raise ValueError
                break
            except ValueError:
                print("Cantidad inválida.")
        total_domingo += cantidad
    print(f"Total vendido en domingo #{domingo}: {total_domingo}")
    total_mensual += total_domingo

print(f"\nTotal mensual de nacatamales vendidos: {total_mensual}")
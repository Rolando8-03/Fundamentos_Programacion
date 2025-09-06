dias = 4
productos = 5
kioscos = 3

ventas = [[[0]*productos for _ in range(dias)] for _ in range(kioscos)]

for k in range(kioscos):
    print(f"\nKiosco #{k+1}")
    for d in range(dias):
        print(f"  Día #{d+1}")
        for p in range(productos):
            while True:
                try:
                    venta = float(input(f"    Producto #{p+1} - Ventas: "))
                    if venta < 0:
                        raise ValueError
                    ventas[k][d][p] += venta
                    break
                except ValueError:
                    print("Venta inválida.")
                    
for k in range(kioscos):
    print(f"\nTotales en Kiosco #{k+1}:")
    for p in range(productos):
        total_producto = sum(ventas[k][d][p] for d in range(dias))
        print(f"  Producto #{p+1}: C$ {total_producto:.2f}")
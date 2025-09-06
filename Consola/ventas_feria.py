dias = 3
stands = 4
productos = 3
total_feria = 0

for d in range(1, dias + 1):
    print(f"\nDía {d}")
    total_dia = 0
    for s in range(1, stands + 1):
        total_stand = 0
        print(f"  Stand {s}")
        for p in range(1, productos + 1):
            while True:
                try:
                    monto = float(input(f"    Producto {p} - Monto vendido: "))
                    if monto < 0:
                        raise ValueError
                    break
                except ValueError:
                    print("Monto inválido.")
            total_stand += monto
        print(f"  Total Stand {s}: C$ {total_stand:.2f}")
        total_dia += total_stand
    print(f"Total Día {d}: C$ {total_dia:.2f}")
    total_feria += total_dia

print(f"\nTotal general feria: C$ {total_feria:.2f}")
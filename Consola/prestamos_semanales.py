categorias = ["Ingeniería", "Salud", "Derecho", "Literatura"]
subcategorias = 3
dias = 5

total_general = 0

for c in categorias:
    print(f"\nCategoría: {c}")
    total_categoria = 0
    for s in range(1, subcategorias + 1):
        total_sub = 0
        print(f"  Subcategoría #{s}")
        for d in range(1, dias + 1):
            while True:
                try:
                    prestamos = int(input(f"    Día {d} - Préstamos: "))
                    if prestamos < 0:
                        raise ValueError
                    break
                except ValueError:
                    print("Número inválido.")
            total_sub += prestamos
        print(f"  Total subcategoría #{s}: {total_sub}")
        total_categoria += total_sub
    print(f"Total en {c}: {total_categoria}")
    total_general += total_categoria

print(f"\nTotal general de préstamos semanales: {total_general}")
print("Bienvenido a la búsqueda de palabras")
palabras = ["python", "java", "c++", "ruby", "javascript", "html", "css", "sql"]

print("\nLista de palabras disponibles:")
print(", ".join(palabras))

def menu():
    print("\n---MENU---")
    print("1. Buscar palabra")
    print("2. Salir")

while True:
    menu()
    try:
        num = int(input("\nIngrese la opción: "))
        if num == 1:
            palabra_buscada = input("\nIngrese una palabra para buscar: ").strip().lower()
            if palabra_buscada in palabras:
                print(f"La palabra '{palabra_buscada}' SÍ está en la lista.")
            else:
                print(f"La palabra '{palabra_buscada}' NO está en la lista.")
            continue
        if num == 2:
            print("Muchas gracias por usar el programa")
            break
        else:
            print("Opción no válida")
            continue
    except ValueError:
        print("Error: Valor no válido")
        continue

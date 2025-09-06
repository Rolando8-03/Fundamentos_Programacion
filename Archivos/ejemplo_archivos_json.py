import json

# 1.- Añade nuevos registros a un archivo JSON
def agregar_frutas_json(nombre_archivo="frutas.json"):
    """Permite al usuario agregar frutas a la lista y guardar en el archivo JSON."""
    try:
        with open(nombre_archivo, "r") as archivo:
            frutas = json.load(archivo)
    except FileNotFoundError:
        frutas = []  # Si el archivo no existe, comienza con una lista vacía
    except json.JSONDecodeError:
        frutas = []  # Si el archivo está vacío o corrupto, comienza con una lista vacía
    while True:
        nueva_fruta = input("Ingrese el nombre de una fruta (o 'fin' para terminar): ").strip()
        if nueva_fruta.lower() == "fin":
            break
        frutas.append(nueva_fruta)
    with open(nombre_archivo, "w") as archivo:
        json.dump(frutas, archivo, indent=4)  # Guarda la lista en el archivo JSON
    print("Frutas actualizadas y guardadas en el archivo JSON.")

def mostrar_frutas_json(nombre_archivo="frutas.json"):
    """Lee y muestra las frutas almacenadas en el archivo JSON."""
    try:
        with open(nombre_archivo, "r") as archivo:
            frutas = json.load(archivo)
        print("Lista de frutas:")
        for fruta in frutas:
            print(fruta)
    except FileNotFoundError:
        print("No se encontró el archivo de frutas.")
    except json.JSONDecodeError:
        print("El archivo de frutas está vacío o corrupto.")

# --- Menú principal ---
while True:
    print("\n--- Menú ---")
    print("1. Agregar frutas")
    print("2. Mostrar frutas")
    print("3. Salir")
    opcion = input("Seleccione una opción: ")
    if opcion == "1":
        agregar_frutas_json()
    elif opcion == "2":
        mostrar_frutas_json()
    elif opcion == "3":
        print("¡Hasta luego!")
        break
    else:
        print("Opción no válida. Intente de nuevo.")

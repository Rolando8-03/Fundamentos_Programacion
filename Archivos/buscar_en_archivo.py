import re

buscar = input("Palabra a buscar: ").strip()
reemplazar = input("Palabra de reemplazo: ").strip()

try:
    with open("documento.txt", "r", encoding="utf-8") as archivo:
        contenido = archivo.read()

    # Creamos un patrón que busque la palabra exacta, sin importar mayúsculas
    patron = re.compile(rf'\b{re.escape(buscar)}\b', re.IGNORECASE)

    # Contamos cuántas veces aparece la palabra
    coincidencias = len(patron.findall(contenido))

    if coincidencias == 0:
        print(f"No se encontró la palabra '{buscar}' en el archivo.")
    else:
        # Reemplazamos todas las coincidencias
        contenido_modificado = patron.sub(reemplazar, contenido)

        with open("modificado.txt", "w", encoding="utf-8") as nuevo:
            nuevo.write(contenido_modificado)

        print(f"Se reemplazaron {coincidencias} ocurrencia(s) de '{buscar}' por '{reemplazar}'.")
except FileNotFoundError:
    print("❌ Error: No se encontró el archivo 'documento.txt'.")

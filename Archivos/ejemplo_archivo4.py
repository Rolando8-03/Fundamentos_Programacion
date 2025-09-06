import re

parrafo_inicial = (
    "La inteligencia artificial está transformando la manera en que vivimos. "
    "Muchos avances tecnológicos dependen ahora del uso de algoritmos sofisticados. "
    "Estudiantes y profesionales están aprendiendo a utilizar estas herramientas para resolver problemas complejos."
)

with open("articulo.txt", "w", encoding="utf-8") as archivo:
    archivo.write(parrafo_inicial)
    print("Archivo 'articulo.txt' creado con un párrafo inicial.\n")

palabra = input("Ingresa la palabra a buscar: ").lower().strip()
contador = 0

try:
    with open("articulo.txt", "r", encoding="utf-8") as archivo:
        for linea in archivo:
            palabras = re.findall(r'\b\w+\b', linea.lower())
            contador += palabras.count(palabra)

    print(f"\n La palabra '{palabra}' aparece {contador} veces en total.")

except FileNotFoundError:
    print(" No se encontró el archivo 'articulo.txt'.")
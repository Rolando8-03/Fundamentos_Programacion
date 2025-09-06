palabra = input("Palabra a filtrar: ").lower()

with open("libro.txt", "r", encoding="utf-8") as archivo, \
     open("filtrado.txt", "w", encoding="utf-8") as salida:
    for linea in archivo:
        if palabra in linea.lower():
            salida.write(linea)

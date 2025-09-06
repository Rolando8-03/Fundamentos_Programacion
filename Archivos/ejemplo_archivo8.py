with open("notas.csv", "r", encoding="utf-8") as archivo, \
     open("promedios.txt", "w", encoding="utf-8") as salida:
    for linea in archivo:
        partes = linea.strip().split(",")
        nombre = partes[0]
        notas = list(map(float, partes[1:]))
        promedio = sum(notas) / len(notas)
        salida.write(f"{nombre}: {promedio:.2f}\n")

#7.- Cálculo de promedios desde un archivo: Supón que tienes un archivo “notas.csv” donde cada línea contiene un nombre de estudiante 
# y una lista de sus calificaciones separadas por comas. Escribe un programa que calcule el promedio de calificaciones de cada estudiante 
# y lo guarde en un archivo “promedios.txt”.

def calcular_promedios(archivo_entrada, archivo_salida):
    # Crear archivo de ejemplo si no existe
    try:
        with open(archivo_entrada, 'x', encoding='utf-8') as f:
            f.write("Juan,90,85,78\n")
            f.write("Ana,100,95,80\n")
            f.write("Luis,70,60,75,85\n")
            f.write("Sofía,88,92,91,85\n")
    except FileExistsError:
        pass

    # Calcular promedios
    try:
        with open(archivo_entrada, 'r', encoding='utf-8') as archivo:
            lineas = archivo.readlines()

        resultados = []
        for linea in lineas:
            partes = linea.strip().split(',')
            if len(partes) < 2:
                continue
            nombre = partes[0]
            try:
                notas = list(map(float, partes[1:]))
                promedio = sum(notas) / len(notas)
                resultados.append(f"{nombre}: {promedio:.2f}")
            except ValueError:
                print(f"Error en línea: {linea.strip()}")
                continue

        with open(archivo_salida, 'w', encoding='utf-8') as salida:
            for resultado in resultados:
                salida.write(resultado + '\n')
        print(f"Promedios guardados en '{archivo_salida}'.")
    except Exception as e:
        print(f"Ocurrió un error: {e}")

# Ejecutar
calcular_promedios("notas.csv", "promedios.txt")
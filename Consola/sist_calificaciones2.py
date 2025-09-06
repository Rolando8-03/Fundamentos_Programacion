def obtener_nota_valida(nombre_evaluacion):
    while True:
        try:
            nota = float(input(f"Ingrese la nota para {nombre_evaluacion} (0-100): "))
            if 0 <= nota <= 100:
                return nota
            else:
                print("La nota debe estar entre 0 y 100.")
        except ValueError:
            print("Entrada inválida. Ingrese un número válido.")

def main():
    try:
        num_estudiantes = int(input("Ingrese la cantidad de estudiantes: "))
        if num_estudiantes <= 0:
            raise ValueError("La cantidad debe ser mayor que cero.")
    except ValueError as e:
        print("Error:", e)
        return

    for i in range(num_estudiantes):
        print(f"\n--- Estudiante #{i+1} ---")
        suma_general = 0
        for j in range(3):  # 3 asignaturas
            print(f"\nAsignatura #{j+1}")
            suma_asignatura = 0
            for k in range(3):  # 3 tareas
                suma_asignatura += obtener_nota_valida(f"Tarea {k+1}")
            suma_asignatura += obtener_nota_valida("Examen")
            promedio_asignatura = suma_asignatura / 4
            suma_general += promedio_asignatura
            print(f"Promedio de Asignatura #{j+1}: {promedio_asignatura:.2f}")
        promedio_estudiante = suma_general / 3
        print(f"Promedio general del estudiante #{i+1}: {promedio_estudiante:.2f}")

if __name__ == "__main__":
    main()
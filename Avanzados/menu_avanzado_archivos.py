import os
import shutil
from datetime import datetime

def manejar_archivos():
    """
    Este programa permite a los usuarios interactuar con archivos y directorios de manera sencilla.
    Funcionalidades:
    1.  Listar archivos y directorios en una ruta específica.
    2.  Crear un nuevo directorio.
    3.  Crear un nuevo archivo de texto y escribir en él.
    4.  Leer el contenido de un archivo de texto.
    5.  Copiar un archivo.
    6.  Mover (renombrar) un archivo o directorio.
    7.  Eliminar un archivo o directorio (con confirmación).
    8.  Mostrar información detallada de un archivo o directorio.
    """

    ruta_actual = os.getcwd()  # Obtiene el directorio de trabajo actual

    while True:
        print("\n--- Manejo de Archivos ---")
        print(f"Ruta actual: {ruta_actual}")
        print("1. Listar archivos y directorios")
        print("2. Crear directorio")
        print("3. Crear archivo de texto y escribir")
        print("4. Leer archivo de texto")
        print("5. Copiar archivo")
        print("6. Mover/Renombrar archivo/directorio")
        print("7. Eliminar archivo/directorio")
        print("8. Mostrar información")
        print("9. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            listar_archivos(ruta_actual)
        elif opcion == "2":
            crear_directorio(ruta_actual)
        elif opcion == "3":
            crear_archivo(ruta_actual)
        elif opcion == "4":
            leer_archivo(ruta_actual)
        elif opcion == "5":
            copiar_archivo(ruta_actual)
        elif opcion == "6":
            mover_archivo(ruta_actual)
        elif opcion == "7":
            eliminar_archivo(ruta_actual)
        elif opcion == "8":
            mostrar_informacion(ruta_actual)
        elif opcion == "9":
            print("Saliendo del programa.")
            break
        else:
            print("Opción no válida. Intente de nuevo.")

def listar_archivos(ruta):
    """Lista los archivos y directorios en la ruta especificada."""

    print(f"\nContenido de: {ruta}")
    try:
        elementos = os.listdir(ruta)
        for elemento in elementos:
            ruta_completa = os.path.join(ruta, elemento)
            if os.path.isfile(ruta_completa):
                print(f"- {elemento} (Archivo)")
            elif os.path.isdir(ruta_completa):
                print(f"- {elemento} (Directorio)")
    except FileNotFoundError:
        print("La ruta especificada no existe.")
    except PermissionError:
        print("No tiene permisos para acceder a esta ruta.")

def crear_directorio(ruta):
    """Crea un nuevo directorio en la ruta especificada."""

    nombre_directorio = input("Ingrese el nombre del nuevo directorio: ")
    ruta_nuevo_directorio = os.path.join(ruta, nombre_directorio)
    try:
        os.mkdir(ruta_nuevo_directorio)
        print(f"Directorio '{nombre_directorio}' creado exitosamente.")
    except FileExistsError:
        print(f"Error: El directorio '{nombre_directorio}' ya existe.")
    except OSError as e:
        print(f"Error al crear el directorio: {e}")

def crear_archivo(ruta):
    """Crea un nuevo archivo de texto y permite escribir en él."""

    nombre_archivo = input("Ingrese el nombre del nuevo archivo de texto: ")
    ruta_nuevo_archivo = os.path.join(ruta, nombre_archivo)
    try:
        with open(ruta_nuevo_archivo, "w") as archivo:
            print("Escriba el contenido del archivo (línea por línea). Para finalizar, ingrese 'FIN':")
            while True:
                linea = input()
                if linea == "FIN":
                    break
                archivo.write(linea + "\n")
        print(f"Archivo '{nombre_archivo}' creado y escrito exitosamente.")
    except FileExistsError:
        print(f"Error: El archivo '{nombre_archivo}' ya existe.")
    except OSError as e:
        print(f"Error al crear el archivo: {e}")

def leer_archivo(ruta):
    """Lee y muestra el contenido de un archivo de texto."""

    nombre_archivo = input("Ingrese el nombre del archivo de texto a leer: ")
    ruta_archivo = os.path.join(ruta, nombre_archivo)
    try:
        with open(ruta_archivo, "r") as archivo:
            contenido = archivo.read()
            print("\n--- Contenido del archivo ---")
            print(contenido)
            print("--- Fin del contenido ---")
    except FileNotFoundError:
        print(f"Error: El archivo '{nombre_archivo}' no se encontró.")
    except IsADirectoryError:
        print(f"Error: '{nombre_archivo}' es un directorio, no un archivo.")
    except OSError as e:
        print(f"Error al leer el archivo: {e}")

def copiar_archivo(ruta):
    """Copia un archivo a otra ubicación."""

    nombre_archivo = input("Ingrese el nombre del archivo a copiar: ")
    ruta_archivo_origen = os.path.join(ruta, nombre_archivo)
    ruta_archivo_destino = input("Ingrese la ruta de destino para la copia: ")  # Solo la ruta, no el nuevo nombre
    try:
        if not os.path.exists(ruta_archivo_destino):
            os.makedirs(ruta_archivo_destino)  # Crea el directorio de destino si no existe
        shutil.copy2(ruta_archivo_origen, ruta_archivo_destino)  # Usa copy2 para preservar metadatos
        print(f"Archivo '{nombre_archivo}' copiado a '{ruta_archivo_destino}' exitosamente.")
    except FileNotFoundError:
        print(f"Error: El archivo '{nombre_archivo}' no se encontró.")
    except IsADirectoryError:
        print(f"Error: '{nombre_archivo}' es un directorio, no un archivo.")
    except OSError as e:
        print(f"Error al copiar el archivo: {e}")

def mover_archivo(ruta):
    """Mueve (o renombra) un archivo o directorio."""

    nombre_original = input("Ingrese el nombre del archivo o directorio a mover/renombrar: ")
    ruta_original = os.path.join(ruta, nombre_original)
    nuevo_nombre = input("Ingrese el nuevo nombre (o la nueva ruta completa): ")
    try:
        shutil.move(ruta_original, nuevo_nombre)
        print(f"'{nombre_original}' movido/renombrado a '{nuevo_nombre}' exitosamente.")
    except FileNotFoundError:
        print(f"Error: '{nombre_original}' no se encontró.")
    except OSError as e:
        print(f"Error al mover/renombrar: {e}")

def eliminar_archivo(ruta):
    """Elimina un archivo o directorio después de la confirmación del usuario."""

    nombre_archivo = input("Ingrese el nombre del archivo o directorio a eliminar: ")
    ruta_archivo = os.path.join(ruta, nombre_archivo)
    confirmacion = input(f"¿Está seguro de que desea eliminar '{nombre_archivo}'? (s/n): ")
    if confirmacion.lower() == "s":
        try:
            if os.path.isfile(ruta_archivo):
                os.remove(ruta_archivo)
                print(f"Archivo '{nombre_archivo}' eliminado.")
            elif os.path.isdir(ruta_archivo):
                shutil.rmtree(ruta_archivo)  # Elimina directorios y su contenido
                print(f"Directorio '{nombre_archivo}' eliminado.")
            else:
                print(f"Error: '{nombre_archivo}' no se encontró.")
        except OSError as e:
            print(f"Error al eliminar: {e}")
    else:
        print("Eliminación cancelada.")

def mostrar_informacion(ruta):
    """Muestra información detallada sobre un archivo o directorio."""

    nombre_archivo = input("Ingrese el nombre del archivo o directorio para mostrar información: ")
    ruta_archivo = os.path.join(ruta, nombre_archivo)
    try:
        if os.path.exists(ruta_archivo):
            estadisticas = os.stat(ruta_archivo)
            print("\n--- Información ---")
            print(f"Nombre: {nombre_archivo}")
            if os.path.isfile(ruta_archivo):
                print("Tipo: Archivo")
            elif os.path.isdir(ruta_archivo):
                print("Tipo: Directorio")
            print(f"Tamaño: {estadisticas.st_size} bytes")
            fecha_creacion = datetime.fromtimestamp(estadisticas.st_ctime).strftime('%Y-%m-%d %H:%M:%S')
            fecha_modificacion = datetime.fromtimestamp(estadisticas.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
            print(f"Fecha de Creación: {fecha_creacion}")
            print(f"Fecha de Modificación: {fecha_modificacion}")
            print("--- Fin de la Información ---")
        else:
            print(f"Error: '{nombre_archivo}' no se encontró.")
    except OSError as e:
        print(f"Error al obtener información: {e}")

if __name__ == "__main__":
    manejar_archivos()

with open("notas.txt", "w", encoding="utf-8") as archivo:
    print("Ingresa tus notas. Escribe 'FIN' para terminar.")
    while True:
        linea = input("> ")
        if linea.upper() == "FIN":
            break
        archivo.write(linea + "\n")

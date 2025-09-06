with open("completo.txt", "w", encoding="utf-8") as completo:
    for nombre in ["parte1.txt" , "parte2.txt"]:
        with open(nombre, "r", encoding="utf-8") as parte:
            completo.write(parte.read())

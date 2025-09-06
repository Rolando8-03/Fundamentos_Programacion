lista = ["Manzana\n", "Pera\n", "Plátano\n"]
with open("frutas.txt", "wb") as archivo:   archivo.writelines(lista)

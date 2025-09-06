frutas=["Manzana\n","Pera\n","Plátano\n"]
with open("frutas.txt","r") as frutas:
    for fruta in frutas:
        frutas.write(fruta + "\n")
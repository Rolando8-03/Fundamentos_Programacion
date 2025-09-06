import json

datos = {
    "nombre": "Ana",
    "edad": 28,
    "ciudad": "Madrid"
}

with open('salida.json', 'w') as archivo:
    json.dump(datos, archivo, indent=4)

# Límite recomendado por PEP 8
limite = 90

# La secuencia que vamos a repetir
secuencia = "0123456789"

# Resultado final y contador
linea = ""
contador = 0

while len(linea + secuencia) <= limite:
    linea += secuencia
    contador += 1

print("Resultado final:")
print(linea)
print("Cantidad de veces que se escribió '0123456789':", contador)
print("Total de caracteres en la línea:", len(linea))
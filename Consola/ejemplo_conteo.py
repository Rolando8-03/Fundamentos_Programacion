import random
print("Bienvenido")
lista=[random.randint(0,10) for i in range (10)]
print("Los números aleatorios son: ",lista)
from collections import Counter
conteo=Counter(lista)
print("El conteo de cada número es el siguiente: ",conteo,sep="\n")
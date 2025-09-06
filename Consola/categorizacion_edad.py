#Categorización de edad
print("Bienvenido")
while True:
    try:
        num=int(input("Ingresa tu edad: "))
        if num<0:
            print("Edad inválida")
    except ValueError:
        print("Edad inválida")
    if num>=0 and num<=11:
        print("Eres un niño")
        break
    elif num>=12 and num<=17:
        print("Eres un adolescente")
        break
    elif num>=18 and num<=64:
        print("Eres un adulto")
        break
    elif num>=65:
        print("Eres un adulto mayor")
        break
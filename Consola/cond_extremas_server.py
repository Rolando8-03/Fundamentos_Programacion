#Detección de condiciones extremas en servidor
print("Bienvenido")
try:
    num1=float(input("Ingrese la temperatura del CPU en °C: "))
    num2=float(input("Ingrese el rendimiento del CPU en %: "))
    if num1>80 or num2>95:
        print("⚠️  ¡Iniciar protocolo de emergencia!")
    else: 
        print("✅  Su CPU está bien")
except ValueError:
    print("No se admiten caracteres")
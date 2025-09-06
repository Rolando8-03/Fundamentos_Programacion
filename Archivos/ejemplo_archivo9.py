from datetime import datetime

evento = input("Escribe el mensaje del evento: ")
fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

with open("log.txt", "a", encoding="utf-8") as log:
    log.write(f"[{fecha_hora}] {evento}\n")

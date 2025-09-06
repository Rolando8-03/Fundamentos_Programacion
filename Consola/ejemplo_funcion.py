class Libro:
    def __init__(self, titulo, autor, año):
        self.titulo = titulo
        self.autor = autor
        self.año = año

# Crear un objeto de tipo Persona
libro1 = Libro(titulo="Don Quijote de la Mancha", autor="Miguel de Cervantes", año=1605)
print(f"Título del libro: {libro1.titulo}, Autor: {libro1.autor}, Año de publicación: {libro1.año}")


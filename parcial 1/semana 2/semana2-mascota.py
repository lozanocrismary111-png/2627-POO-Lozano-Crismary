class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def presentarse(self):
        print(f"Hola, soy {self.nombre}, un {self.especie} de {self.edad} años.")

    def cumplir_anios(self):
        self.edad += 1
        print(f"{self.nombre} ahora tiene {self.edad} años.")


mascota1 = Mascota("Milo", "perro", 2)
mascota2 = Mascota("Cheto", "gato", 7)

mascota1.presentarse()
mascota2.presentarse()
mascota1.cumplir_anios()
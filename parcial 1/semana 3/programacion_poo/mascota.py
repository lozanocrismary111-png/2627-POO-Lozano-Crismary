
# Clase Mascota

class Mascota:

    # Constructor: inicializa los atributos del objeto
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método que muestra la información de la mascota
    def mostrar_informacion(self):
        print("\n===== INFORMACIÓN DE LA MASCOTA =====")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} año(s)")

    # Método que muestra el sonido según la especie
    def hacer_sonido(self):
        if self.especie.lower() == "ajolote":
            print(f"{self.nombre} hace: Blub blub...")
        elif self.especie.lower() == "tarantula":
            print(f"{self.nombre} hace: Tss tss...")
        else:
            print(f"{self.nombre} hace un sonido misterioso...")
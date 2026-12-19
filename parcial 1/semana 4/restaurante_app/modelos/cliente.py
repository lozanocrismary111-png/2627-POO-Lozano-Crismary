# ==========================================
# Modelo Cliente
# Representa a una persona que consume en el restaurante
# ==========================================

class Cliente:

    # Constructor: inicializa los atributos del cliente
    def __init__(self, nombre, telefono, mesa):
        self.nombre = nombre
        self.telefono = telefono
        self.mesa = mesa

    # Devuelve la información completa del cliente
    def mostrar_informacion(self):
        return f"Cliente: {self.nombre} | Teléfono: {self.telefono} | Mesa: {self.mesa}"

    # Define cómo se muestra el objeto al usar print()
    def __str__(self):
        return f"{self.nombre} (Mesa {self.mesa})"
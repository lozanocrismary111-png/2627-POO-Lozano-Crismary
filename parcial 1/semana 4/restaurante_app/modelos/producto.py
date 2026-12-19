# ==========================================
# Modelo Producto
# Representa un plato o bebida del restaurante
# ==========================================

class Producto:

    # Constructor: inicializa los atributos del producto
    def __init__(self, nombre, categoria, precio):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    # Devuelve la información completa del producto
    def mostrar_informacion(self):
        return f"Producto: {self.nombre} | Categoría: {self.categoria} | Precio: ${self.precio:.2f}"

    # Define cómo se muestra el objeto al usar print()
    def __str__(self):
        return f"{self.nombre} - ${self.precio:.2f}"
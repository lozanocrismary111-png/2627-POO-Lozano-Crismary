# ==========================================
# Servicio Restaurante
# Administra los productos y clientes del sistema
# ==========================================

class Restaurante:

    # Constructor: crea las listas vacías de productos y clientes
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    # Agrega un objeto Producto a la lista de productos
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Agrega un objeto Cliente a la lista de clientes
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Muestra todos los productos registrados
    def mostrar_productos(self):
        print("\n===== PRODUCTOS DEL MENÚ =====")
        for producto in self.productos:
            print(producto.mostrar_informacion())

    # Muestra todos los clientes registrados
    def mostrar_clientes(self):
        print("\n===== CLIENTES REGISTRADOS =====")
        for cliente in self.clientes:
            print(cliente.mostrar_informacion())

    # Define cómo se muestra el restaurante al usar print()
    def __str__(self):
        return (f"Restaurante {self.nombre} | "
                f"Productos: {len(self.productos)} | "
                f"Clientes: {len(self.clientes)}")
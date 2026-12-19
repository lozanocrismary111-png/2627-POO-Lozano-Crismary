# ==========================================
# Archivo principal del programa
# Crea los objetos y coordina el sistema
# ==========================================

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear objetos Producto
producto1 = Producto("Encebollado", "Plato fuerte", 3.50)
producto2 = Producto("Ceviche de camarón", "Entrada", 5.00)
producto3 = Producto("Jugo de naranjilla", "Bebida", 1.50)

# Crear objetos Cliente
cliente1 = Cliente("Carlos López", "0991234567", 4)
cliente2 = Cliente("María Gómez", "0987654321", 7)

# Crear el servicio principal
restaurante = Restaurante("Sabores de la Amazonía")

# Agregar objetos al restaurante
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar la información registrada
print(restaurante)
restaurante.mostrar_productos()
restaurante.mostrar_clientes()

# Uso de __str__() directamente con print()
print("\n===== RESUMEN CON __str__() =====")
print(producto1)
print(cliente1)
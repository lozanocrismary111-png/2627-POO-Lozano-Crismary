
# Programación Tradicional

# Función que solicita los datos de la mascota por teclado
def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad (en años): "))

    return nombre, especie, edad


# Función que muestra los datos de forma organizada
def mostrar_mascota(nombre, especie, edad):
    print("\n===== INFORMACIÓN DE LA MASCOTA =====")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} año(s)")


# Programa principal

nombre, especie, edad = registrar_mascota()

mostrar_mascota(nombre, especie, edad)
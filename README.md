# 2627-POO-Lozano-Crismary
# Tarea Semana 3: Programación Tradicional vs POO

**Estudiante:** Crismary Zoila Lozano Macias
**Asignatura:** Programación Orientada a Objetos

## Descripción de los programas

Ambos programas resuelven el mismo problema: registrar y mostrar la
información básica de una mascota (nombre, especie y edad).

- **programacion_tradicional/tradicional.py**: usa variables y funciones
  (`registrar_mascota` y `mostrar_mascota`). Los datos se piden por teclado.
  No utiliza clases ni objetos.
- **programacion_poo/**: usa la clase `Mascota` (en `mascota.py`) con los
  atributos `nombre`, `especie` y `edad`, y los métodos
  `mostrar_informacion()` y `hacer_sonido()`. En `main.py` se crean dos
  objetos y se ejecutan sus métodos.

## Cómo ejecutar

    python programacion_tradicional/tradicional.py
    python programacion_poo/main.py

## Reflexión

En la programación tradicional los datos y las funciones están separados:
las variables se pasan de una función a otra y el programa avanza paso a
paso. Es sencillo para problemas pequeños, pero si se quisieran manejar
muchas mascotas habría que repetir variables y funciones.

En la programación orientada a objetos los datos (atributos) y las acciones
(métodos) se agrupan dentro de la clase `Mascota`. Esto permite crear
varios objetos sin repetir código, y el programa queda más organizado y
fácil de mantener. Además, la clase aplica abstracción, porque representa
una mascota real con sus características y comportamientos.
# Programa tradicional: registra y muestra los datos de una mascota.

# Función para pedir los datos por teclado
def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (perro, gato, etc.): ")
    edad = int(input("Ingrese la edad de la mascota: "))
    return nombre, especie, edad

# Función para mostrar la información
def mostrar_mascota(nombre, especie, edad):
    print("\n===== DATOS DE LA MASCOTA =====")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} años")

# Programa principal
nombre, especie, edad = registrar_mascota()
mostrar_mascota(nombre, especie, edad)

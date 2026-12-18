# Clase Mascota: guarda los datos de una mascota y muestra su información.

class Mascota:

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre    # Nombre de la mascota
        self.especie = especie  # Perro, gato, etc.
        self.edad = edad        # Edad en años

    def mostrar_informacion(self):
        # Muestra los datos de la mascota
        print("\n===== DATOS DE LA MASCOTA =====")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} años")

    def hacer_sonido(self):
        # Muestra el sonido según la especie
        if self.especie == "perro":
            print(f"{self.nombre} dice: Guau guau")
        elif self.especie == "gato":
            print(f"{self.nombre} dice: Miau")
        else:
            print(f"{self.nombre} hace un sonido.")

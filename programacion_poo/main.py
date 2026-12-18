# Programa principal usando POO: crea dos mascotas y muestra sus datos.

# Importamos la clase Mascota del archivo mascota.py
from mascota import Mascota

# Creamos las mascotas
mascota1 = Mascota("Firulais", "perro", 3)
mascota2 = Mascota("Michi", "gato", 2)

# Mostramos la información y el sonido de cada mascota
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

print()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()

# Gestión de Mascotas

- **Estudiante:** Jhonny Marcelo Lara Méndez
- **Asignatura:** Programación Orientada a Objetos
- **Tarea:** Semana 3

## Descripción

En esta tarea se resolvió el mismo problema de dos formas: registrar y mostrar los datos de una mascota. Primero se hizo con programación tradicional, usando funciones, variables y datos pedidos por teclado. Después se hizo con Programación Orientada a Objetos, usando una clase `Mascota` y creando objetos.

## Estructura

```text
programacion_tradicional/
└── tradicional.py
programacion_poo/
├── main.py
└── mascota.py
```

- `programacion_tradicional/tradicional.py`: pide por teclado el nombre, la especie y la edad de la mascota, y luego muestra los datos con funciones.
- `programacion_poo/mascota.py`: contiene la clase `Mascota` con sus atributos y los métodos `mostrar_informacion()` y `hacer_sonido()`.
- `programacion_poo/main.py`: importa la clase `Mascota`, crea dos objetos y ejecuta sus métodos.

## Ejecución

Para el programa tradicional, entrar a la carpeta `programacion_tradicional` y ejecutar:

```bash
python tradicional.py
```

Para el programa orientado a objetos, entrar a la carpeta `programacion_poo` y ejecutar:

```bash
python main.py
```

## Reflexión

Lo que entendí al hacer las dos versiones es que en la programación tradicional los datos se guardan en variables separadas y las funciones trabajan con ellos. En cambio, en la POO los datos y las acciones se juntan dentro de un objeto, por ejemplo la mascota tiene su nombre, especie y edad, y también sabe mostrar su información y hacer su sonido. Siento que la POO ordena mejor la información y es más fácil de entender cuando el programa empieza a crecer.

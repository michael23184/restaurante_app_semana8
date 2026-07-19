# Sistema Restaurante App

## Descripción del proyecto

Este proyecto consiste en un sistema de gestión para un restaurante desarrollado en Python aplicando Programación Orientada a Objetos (POO), organización modular y buenas prácticas de programación.

La aplicación permite administrar productos del restaurante como platillos y bebidas, además del registro de clientes mediante un menú interactivo en consola.

## Estructura del proyecto


restaurante_app/
│
├── README.md
├── main.py
│
├── modelos/
│ ├── init.py
│ ├── producto.py
│ └── cliente.py
│
└── servicios/
├── init.py
└── restaurante.py


## Organización del sistema

### Carpeta modelos

Contiene las clases que representan las entidades principales del sistema.

### producto.py

Contiene:

- `Producto`: clase base del sistema.
- `Platillo`: clase que hereda de Producto.
- `Bebida`: clase que hereda de Producto.

Se aplica herencia y polimorfismo mediante el método `mostrar_informacion()`.

### cliente.py

Contiene la clase `Cliente`, utilizando `@dataclass` para una definición clara de sus atributos.

### Carpeta servicios

Contiene la lógica de gestión del restaurante.

### restaurante.py

La clase `Restaurante` se encarga de:

- Registrar productos.
- Registrar clientes.
- Mostrar información almacenada.

Mantiene separada la lógica del sistema de la interacción con el usuario.

### main.py

Contiene el menú interactivo que permite al usuario utilizar las funciones del sistema.

## Aplicación de principios SOLID

### S - Responsabilidad Única

Cada clase tiene una responsabilidad específica:

- Los modelos representan objetos del sistema.
- Restaurante administra la información.
- main.py gestiona la interacción con el usuario.

### O - Abierto/Cerrado

El sistema permite agregar nuevos tipos de productos mediante herencia sin modificar las clases existentes.

### L - Sustitución de Liskov

Las clases Platillo y Bebida pueden utilizarse como objetos Producto manteniendo su comportamiento esperado.

### I - Segregación de Interfaces

Cada clase contiene solamente los métodos relacionados con su función.

### D - Inversión de Dependencias

La estructura mantiene separados los componentes del sistema para facilitar modificaciones futuras.

## Tecnologías utilizadas

- Python 3.14
- Programación Orientada a Objetos
- Visual Studio Code
- Git y GitHub

## Autor

Michael Heras
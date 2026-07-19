from dataclasses import dataclass


@dataclass
class Producto:
    nombre: str
    precio: float

    def mostrar_informacion(self):
        return f"Producto: {self.nombre} | Precio: ${self.precio:.2f}"


@dataclass
class Platillo(Producto):
    categoria: str

    def mostrar_informacion(self):
        return (
            f"Platillo: {self.nombre} | "
            f"Precio: ${self.precio:.2f} | "
            f"Categoría: {self.categoria}"
        )


@dataclass
class Bebida(Producto):
    tamaño: str

    def mostrar_informacion(self):
        return (
            f"Bebida: {self.nombre} | "
            f"Precio: ${self.precio:.2f} | "
            f"Tamaño: {self.tamaño}"
        )
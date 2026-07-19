from modelos.producto import Producto, Platillo, Bebida
from modelos.cliente import Cliente


class Restaurante:

    def __init__(self):
        self.productos = []
        self.clientes = []

    def registrar_producto(self, producto: Producto):
        self.productos.append(producto)

    def registrar_platillo(self, nombre, precio, categoria):
        platillo = Platillo(nombre, precio, categoria)
        self.productos.append(platillo)

    def registrar_bebida(self, nombre, precio, tamaño):
        bebida = Bebida(nombre, precio, tamaño)
        self.productos.append(bebida)

    def registrar_cliente(self, cliente: Cliente):
        self.clientes.append(cliente)

    def mostrar_productos(self):
        for producto in self.productos:
            print(producto.mostrar_informacion())

    def mostrar_clientes(self):
        for cliente in self.clientes:
            print(cliente.mostrar_informacion())
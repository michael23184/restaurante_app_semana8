from servicios.restaurante import Restaurante
from modelos.cliente import Cliente


def menu():
    restaurante = Restaurante()

    while True:
        print("\n===== SISTEMA RESTAURANTE =====")
        print("1. Registrar platillo")
        print("2. Registrar bebida")
        print("3. Mostrar productos")
        print("4. Registrar cliente")
        print("5. Mostrar clientes")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre del platillo: ")
            precio = float(input("Precio: "))
            categoria = input("Categoría: ")

            restaurante.registrar_platillo(nombre, precio, categoria)
            print("Platillo registrado correctamente.")

        elif opcion == "2":
            nombre = input("Nombre de la bebida: ")
            precio = float(input("Precio: "))
            tamaño = input("Tamaño: ")

            restaurante.registrar_bebida(nombre, precio, tamaño)
            print("Bebida registrada correctamente.")

        elif opcion == "3":
            restaurante.mostrar_productos()

        elif opcion == "4":
            nombre = input("Nombre del cliente: ")
            cedula = input("Cédula del cliente: ")

            cliente = Cliente(nombre, cedula)
            restaurante.registrar_cliente(cliente)
            print("Cliente registrado correctamente.")

        elif opcion == "5":
            restaurante.mostrar_clientes()

        elif opcion == "6":
            print("Programa finalizado.")
            break

        else:
            print("Opción no válida.")


if __name__ == "__main__":
    menu()
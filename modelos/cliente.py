from dataclasses import dataclass

@dataclass
class Cliente:
    nombre: str
    cedula: str

    def mostrar_informacion(self):
        return f"Cliente: {self.nombre} | Cédula: {self.cedula}"


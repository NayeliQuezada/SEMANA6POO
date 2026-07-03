from modelos.producto import Producto

class Bebida(Producto):
    """
    Representa una bebida del restaurante.
    """

    def __init__(self, nombre, precio, disponibilidad, volumen):
        super().__init__(nombre, precio, disponibilidad)
        self.volumen = volumen

    def mostrar_informacion(self):
        """
        Muestra la información de la bebida.
        """
        print("\n===== BEBIDA =====")
        print(f"Nombre: {self.nombre}")
        print(f"Precio: ${self.obtener_precio()}")
        print(f"Disponible: {self.disponibilidad}")
        print(f"Volumen: {self.volumen} ml")
from modelos.producto import Producto

class Platillo(Producto):
    """
    Representa un platillo de parrillada.
    """

    def __init__(self, nombre, precio, disponibilidad, calorias):
        super().__init__(nombre, precio, disponibilidad)
        self.calorias = calorias

    def mostrar_informacion(self):
        """
        Muestra la información del platillo.
        """
        print("\n===== PLATILLO =====")
        print(f"Nombre: {self.nombre}")
        print(f"Precio: ${self.obtener_precio()}")
        print(f"Disponible: {self.disponibilidad}")
        print(f"Calorías: {self.calorias}")

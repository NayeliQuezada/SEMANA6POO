class Producto:
    """
    Clase padre que representa un producto general
    disponible en el restaurante.
    """

    def __init__(self, nombre, precio, disponibilidad):
        """
        Inicializa un producto.

        Args:
            nombre (str): Nombre del producto.
            precio (float): Precio del producto.
            disponibilidad (bool): Disponibilidad del producto.
        """
        self.nombre = nombre
        self.__precio = precio  # Atributo encapsulado
        self.disponibilidad = disponibilidad

    def obtener_precio(self):
        """
        Retorna el precio actual del producto.

        Returns:
            float: Precio del producto.
        """
        return self.__precio

    def cambiar_precio(self, nuevo_precio):
        """
        Modifica el precio del producto.

        Args:
            nuevo_precio (float): Nuevo precio a asignar.
        """
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
            print("Precio actualizado correctamente.")
        else:
            print("Error: El precio debe ser mayor que cero.")

    def mostrar_informacion(self):
        """
        Muestra la información general del producto.
        Este método será sobrescrito por las clases hijas.
        """
        print("\n===== PRODUCTO =====")
        print(f"Nombre: {self.nombre}")
        print(f"Precio: ${self.__precio}")
        print(f"Disponible: {self.disponibilidad}")
from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

# Crear restaurante
restaurante = Restaurante()

# Crear platillos
platillo1 = Platillo(
    "Parrillada Mixta",
    18.50,
    True,
    1200
)

platillo2 = Platillo(
    "Costillas BBQ",
    15.75,
    True,
    950
)

# Crear bebidas
bebida1 = Bebida(
    "Limonada Natural",
    2.50,
    True,
    500
)

bebida2 = Bebida(
    "Té Helado",
    2.00,
    True,
    450
)

# Encapsulación
print("\nPrecio original:")
print(platillo1.obtener_precio())

platillo1.cambiar_precio(19.50)

print("Nuevo precio:")
print(platillo1.obtener_precio())

# Registrar productos
restaurante.registrar_platillo(platillo1)
restaurante.registrar_platillo(platillo2)

restaurante.registrar_bebida(bebida1)
restaurante.registrar_bebida(bebida2)

# Mostrar productos
restaurante.mostrar_productos()
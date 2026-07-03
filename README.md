# Restaurante App - Parrilladas

## Autor
Nayeli Quezada

## Descripción
Aplicación desarrollada en Python para gestionar los productos de un restaurante especializado en parrilladas utilizando Programación Orientada a Objetos.

# 📁 Estructura del proyecto

```text
restaurante_app/
│
├── modelos/
│   ├── producto.py
│   ├── platillo.py
│   └── bebida.py
│
├── servicios/
│   └── restaurante.py
│
├── main.py
└── README.md
```

## Principios aplicados

### Herencia
Las clases Platillo y Bebida heredan de la clase Producto.

### Encapsulación
El atributo __precio se encuentra encapsulado y solo puede modificarse mediante métodos específicos.

### Polimorfismo
Las clases Platillo y Bebida sobrescriben el método mostrar_informacion(), permitiendo mostrar información diferente para cada tipo de producto.

## Productos registrados

### Platillos
- Parrillada Mixta
- Costillas BBQ

### Bebidas
- Limonada Natural
- Té Helado

## Reflexión
La Programación Orientada a Objetos permite organizar el código de manera eficiente, facilitando la reutilización, el mantenimiento y la escalabilidad de los sistemas informáticos.

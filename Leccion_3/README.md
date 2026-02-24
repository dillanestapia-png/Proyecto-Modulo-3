# Proyecto Módulo 3 - Lección 3

En esta tercera fase, se incorpora una capa de inteligencia mediante el uso de lógica condicional. El sistema ahora no solo captura datos, sino que los evalúa para determinar si son válidos y los clasifica según reglas de negocio predefinidas.

Tareas Realizadas
Se utilizaron estructuras `if`, `elif` y `else` para categorizar los productos según su rango de precio.
Se implementaron validaciones condicionales para evitar el ingreso de datos ilógicos, como precios negativos o stock menor a cero.
Uso de expresiones booleanas y lógica anidada para determinar estados específicos del inventario (ej: Disponible vs. Agotado).
Se creó el archivo validaciones.py para separar la lógica de control del flujo principal, facilitando el mantenimiento del código.

Archivos
main.py: Punto de entrada que coordina la captura y la posterior validación del producto.
modulos/validaciones.py: Módulo que contiene las reglas de negocio y validaciones condicionales.
modulos/datos_basicos.py: Módulo de captura de datos (heredado de la Lección 2).
modulos/__init__.py: Archivo de inicialización del paquete.

Reglas
1. Validación de Existencia:Un producto solo es válido si su precio es mayor a $0.
2. Clasificación - Menor a $5.000: Económico.
    Entre $5.000 y $20.000: Estándar.
    Mayor a $20.000: Premium.
3. Control de Stock: Notificación inmediata si el stock ingresado es igual a 0.

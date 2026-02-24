# Proyecto Módulo 3 - Lección 5

En la 5 lección  Se han implementado las cuatro estructuras de datos fundamentales de Python (Listas, Diccionarios, Tuplas y Sets) para resolver problemas específicos de integridad, seguridad y eficiencia en el manejo de la información.

Tareas Realizadas
Implementación de constantes inmutables para definir los roles de acceso al sistema (Admin, Vendedor, Invitado), asegurando que estos valores no sean modificados durante la ejecución.
Uso de conjuntos para garantizar la unicidad de los identificadores (IDs) de productos, permitiendo una validación de duplicados de alta velocidad.
Organización del inventario mediante una lista que almacena diccionarios complejos, representando cada producto como una entidad con múltiples atributos.
Aplicación de métodos avanzados como .add() para sets, .append() para listas, y .values() para la extracción eficiente de datos en diccionarios.

Archivos
main.py: Orquestador que integra las validaciones de unicidad y el control de acceso por roles.
modulos/gestion_datos.py: Módulo central que administra el estado de las colecciones.
modulos/menu.py: Interfaz que utiliza iteración sobre tuplas para la selección de roles.
modulos/validaciones.py: Lógica de verificación de duplicados basada en pertenencia a conjuntos.


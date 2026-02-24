# Sistema de Gestión de Productos - Lección 3

from modulos.datos_basicos import capturar_producto
from modulos.validaciones import validar_producto

def ejecutar_sistema():
    print(f"{'='*40}")
    print(f"{'CONTROL DE CALIDAD Y VALIDACIÓN'.center(40)}")
    print(f"{'='*40}\n")

    producto = capturar_producto()

    es_valido, categoria = validar_producto(producto["precio"], producto["cantidad"])

    if es_valido:
        print(f"\n[SISTEMA]: El producto '{producto['nombre']}' es VÁLIDO.")
        print(f"Categoría asignada: {categoria}")
        
        if producto["cantidad"] > 100:
            print("Estado de Stock: Alto nivel de inventario.")
        elif producto["cantidad"] > 0:
            print(f"Estado de Stock: Disponible ({producto['cantidad']} unidades).")
        else:
            print("Estado de Stock: AGOTADO.")
    else:
        print("\n[RECHAZADO]: Los datos ingresados no cumplen con las reglas de negocio.")
        print("Asegúrese de que el precio sea mayor a 0 y el stock no sea negativo.")

if __name__ == "__main__":
    ejecutar_sistema()
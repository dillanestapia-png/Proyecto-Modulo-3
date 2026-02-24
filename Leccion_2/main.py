# Sistema de Gestión de Productos - Lección 2

from modulos.datos_basicos import capturar_producto

def ejecutar_sistema():
    print(f"{'='*40}")
    print(f"{'GESTIÓN DE INVENTARIO V2.0'.center(40)}")
    print(f"{'='*40}\n")

producto = capturar_producto()

valor_total_stock = producto["precio"] * producto["cantidad"]

print(f"\n{'*'*40}")
print(f"RESUMEN DE CARGA EXITOSA")
print(f"{'*'*40}")
print(f"Producto: {producto['nombre']}")
print(f"Precio Unitario: ${producto['precio']:.2f}")
print(f"Cantidad: {producto['cantidad']} unidades")
print(f"Valorización Total: ${valor_total_stock:.2f}")
print(f"{'*'*40}")    

if __name__ == "__main__":  ejecutar_sistema()
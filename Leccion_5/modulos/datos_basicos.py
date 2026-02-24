def capturar_producto():
    """
    Solicita datos al usuario para crear un registro de producto.
    """
    print("\n--- Entrada de Datos de Producto ---")
    
    nombre = str(input("Nombre del artículo: "))
    
    try:
        precio = float(input("Precio unitario: "))
        cantidad = int(input("Cantidad inicial: "))
    except ValueError:
        print("[AVISO]: Datos numéricos incorrectos. Se usarán valores base.")
        precio = 0.0
        cantidad = 0

    return {
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }
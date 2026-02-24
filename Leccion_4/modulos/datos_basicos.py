def capturar_producto():
    
    print("\n--- Formulario de Registro ---")
    
    nombre = str(input("Nombre del producto: "))
    
    try:
        precio = float(input("Precio unitario: "))
        stock = int(input("Cantidad inicial en stock: "))
    except ValueError:
        print("[ERROR]: Entrada numérica no válida. Se asignarán valores en cero.")
        precio = 0.0
        stock = 0

    return {
        "nombre": nombre,
        "precio": precio,
        "cantidad": stock
    }
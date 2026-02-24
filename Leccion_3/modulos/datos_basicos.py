def capturar_producto():
    
    print("--- Captura de Datos del Producto ---")
    
    nombre = str(input("Nombre del producto: "))
    
    try:
        precio = float(input("Precio unitario: "))
        stock = int(input("Cantidad inicial: "))
    except ValueError:
        print("[AVISO]: Dato numérico inválido detectado. Se asignará 0 por defecto.")
        precio = 0.0
        stock = 0

    producto = {
        "nombre": nombre,
        "precio": precio,
        "cantidad": stock
    }
    
    return producto
def capturar_producto():
    
    print("\n--- Formulario de Ingreso ---")
    nombre = input("Nombre: ").strip()
    
    try:
        precio = float(input("Precio: "))
        cantidad = int(input("Stock inicial: "))
    except ValueError:
        
        precio = 0.0
        cantidad = 0
        
    return {
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }
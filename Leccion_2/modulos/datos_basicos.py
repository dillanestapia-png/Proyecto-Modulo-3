def capturar_producto():
    
    print("--- Ingreso de Nuevo Producto ---")
    
    nombre = input("Ingrese el nombre del producto: ")
    
    try:
        precio = float(input("Ingrese el precio unitario: "))
        stock = int(input("Ingrese la cantidad en stock: "))
    except ValueError:
    
        print("Error: El precio debe ser decimal y el stock un número entero.")
        precio = 0.0
        stock = 0

    producto = {
        "nombre": nombre,
        "precio": precio,
        "cantidad": stock
    }
    
    return producto
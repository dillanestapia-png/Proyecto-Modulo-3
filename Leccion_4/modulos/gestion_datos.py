def listar_productos(lista_productos):
    
    if not lista_productos:
        print("\n[AVISO]: No hay productos registrados aún.")
    else:
        print("\n--- LISTADO DE INVENTARIO ---")
        for producto in lista_productos:
            print(f"ID: {lista_productos.index(producto) + 1} | "
                  f"Nombre: {producto['nombre']} | "
                  f"Stock: {producto['cantidad']}")
def inicializar_inventario():
   
    inventario = []
    ids_registrados = set()
    roles = ("Admin", "Vendedor")
    return inventario, ids_registrados, roles

def guardar_producto(inventario, ids_set, nuevo_producto, id_unico):
    
    if id_unico in ids_set:
        return False
    
    nuevo_producto["id"] = id_unico
    
    ids_set.add(id_unico)
    inventario.append(nuevo_producto)
    return True

def obtener_lista_nombres(inventario):
    
    return [p["nombre"] for p in inventario]
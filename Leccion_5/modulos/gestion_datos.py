def inicializar_estructuras():
   
    roles_sistema = ("Admin", "Vendedor", "Invitado")
    
    ids_productos = set() 
    
    inventario = [] 
    
    return roles_sistema, ids_productos, inventario

def registrar_en_inventario(lista, conjunto_ids, producto_dict, id_nuevo):
    
    if id_nuevo in conjunto_ids: 
        print(f"[ERROR]: El ID '{id_nuevo}' ya existe. El registro fue rechazado.")
        return False
    
    conjunto_ids.add(id_nuevo) 
    lista.append(producto_dict)
    return True

def mostrar_resumen(lista):
    
    print("\n--- Vista de Inventario ---")
    for p in lista:
        
        valores = list(p.values())
        print(f"Producto: {valores[0]} | Precio: ${valores[1]} | Stock: {valores[2]}")
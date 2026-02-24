def validar_id_unico(id_nuevo, conjunto_ids):
   
    if id_nuevo in conjunto_ids:
        return False
    return True

def validar_datos_producto(precio, stock):
    
    if precio <= 0:
        return False, "Precio inválido"
    
    if stock < 0:
        return False, "Stock negativo"
    
    if precio < 5000:
        cat = "Económico"
    elif precio <= 20000:
        cat = "Estándar"
    else:
        cat = "Premium"
        
    return True, cat

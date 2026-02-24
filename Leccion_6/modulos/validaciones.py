def validar_campos_completos(producto_dict):
   
    if not producto_dict["nombre"].strip():
        return False
    return True

def validar_rango_precio(precio, minimo=1, maximo=1000000):
   
    if minimo <= precio <= maximo:
        return True
    return False

def obtener_estado_stock(cantidad):
    
    if cantidad == 0:
        return "AGOTADO"
    elif cantidad < 5:
        return "STOCK CRÍTICO"
    else:
        return "STOCK DISPONIBLE"
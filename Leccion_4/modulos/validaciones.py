def validar_producto(precio, stock):
    
    if precio <= 0:
        print("[ERROR]: El precio debe ser un valor positivo.")
        return False, "Inválido"
    
    if stock < 0:
        print("[ERROR]: No se puede registrar stock negativo.")
        return False, "Inválido"
   
    if precio < 5000:
        categoria = "Económico"
    elif precio <= 20000:
        categoria = "Estándar"
    else:
        categoria = "Premium"

    
    return True, categoria
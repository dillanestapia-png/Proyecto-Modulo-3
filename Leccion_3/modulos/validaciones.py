def validar_producto(precio, stock):
  
    if precio <= 0:
        categoria_precio = "Inválido"
        es_valido = False
    elif precio < 5000:
        categoria_precio = "Económico"
        es_valido = True
    elif precio <= 20000:
        categoria_precio = "Estándar"
        es_valido = True
    else:
        categoria_precio = "Premium"
        es_valido = True

    if es_valido:
        if stock < 0:
            print("[error de validación]: El stock no puede ser una cifra negativa.")
            es_valido = False
        elif stock == 0:
            print("[AVISO]: Producto validado pero se encuentra sin existencias.")
    
    return es_valido, categoria_precio
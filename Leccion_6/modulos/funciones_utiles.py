def calcular_valor_total(inventario):
    
    total = 0.0
    for producto in inventario:
        total += producto["precio"] * producto["cantidad"]
    return total

def obtener_reporte_extremos(inventario):
   
    if not inventario:
        return "N/A", "N/A"

    
    producto_caro = max(inventario, key=lambda p: p["precio"])
    
    
    producto_bajo_stock = min(inventario, key=lambda p: p["cantidad"])
    
    return producto_caro["nombre"], producto_bajo_stock["nombre"]

def aplicar_descuento(precio, porcentaje):
    """
    Función de utilidad para cálculos rápidos.
    """
    return precio * (1 - (porcentaje / 100))
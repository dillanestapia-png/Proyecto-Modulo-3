from modulos.menu import mostrar_menu_principal, solicitar_id
from modulos.datos_basicos import capturar_producto
from modulos.gestion_datos import inicializar_inventario, guardar_producto
from modulos.validaciones import validar_rango_precio, obtener_estado_stock
from modulos.funciones_utiles import calcular_valor_total, obtener_reporte_extremos

def main():
   
    inventario, ids_unicos, roles = inicializar_inventario()
    usuario_actual = "Administrador" 

    while True:
       
        opcion = mostrar_menu_principal(usuario_actual)

        if opcion == "1":
            id_nuevo = solicitar_id()
            datos = capturar_producto()
            
            
            if validar_rango_precio(datos["precio"]):
                exito = guardar_producto(inventario, ids_unicos, datos, id_nuevo)
                if exito:
                    estado = obtener_estado_stock(datos["cantidad"])
                    print(f"\n[OK]: Producto guardado. Estado: {estado}")
                else:
                    print("\n[ERROR]: El ID ya existe.")
            else:
                print("\n[ERROR]: El precio está fuera del rango permitido.")

        elif opcion == "2":
            
            total = calcular_valor_total(inventario)
            p_caro, p_bajo = obtener_reporte_extremos(inventario)
            
            print(f"\n{'*'*30}")
            print(f"VALOR TOTAL: ${total:,.2f}")
            print(f"MÁS COSTOSO: {p_caro}")
            print(f"MENOR STOCK: {p_bajo}")
            print(f"{'*'*30}")

        elif opcion == "3":
            id_buscado = solicitar_id()
            if id_buscado in ids_unicos:
                print(f"El ID {id_buscado} está registrado y activo.")
            else:
                print("ID no encontrado.")

        elif opcion == "4":
            print(f"Cerrando sistema... ¡Hasta luego, {usuario_actual}!")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
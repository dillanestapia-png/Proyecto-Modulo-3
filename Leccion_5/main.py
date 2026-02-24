from modulos.menu import mostrar_menu, seleccionar_rol
from modulos.datos_basicos import capturar_producto
from modulos.validaciones import validar_datos_producto, validar_id_unico
from modulos.gestion_datos import inicializar_estructuras, registrar_en_inventario, mostrar_resumen

def ejecutar_sistema():
    
    roles, ids_unicos, inventario = inicializar_estructuras()
    
    
    rol_usuario = seleccionar_rol(roles)
    
    while True:
        opcion = mostrar_menu(rol_usuario)
        
        if opcion == "1":
            
            id_nuevo = input("Asigne un ID único al producto: ")
            
            if validar_id_unico(id_nuevo, ids_unicos):
                datos = capturar_producto()
                es_valido, categoria = validar_datos_producto(datos["precio"], datos["cantidad"])
                
                if es_valido:
                    
                    registrar_en_inventario(inventario, ids_unicos, datos, id_nuevo)
                    print(f"\n[ÉXITO]: Producto categorizado como {categoria} y registrado.")
                else:
                    print("\n[ERROR]: Datos de precio o stock no válidos.")
            else:
                print(f"\n[ERROR]: El ID '{id_nuevo}' ya existe en el sistema.")
                
        elif opcion == "2":
            
            mostrar_resumen(inventario)
            
        elif opcion == "3":
            
            id_buscado = input("Ingrese ID a verificar: ")
            if id_buscado in ids_unicos:
                print(f"El ID {id_buscado} está registrado en el inventario.")
            else:
                print("ID no encontrado.")
                
        elif opcion == "4":
            print(f"Cerrando sesión de {rol_usuario}. ¡Adiós!")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    ejecutar_sistema()
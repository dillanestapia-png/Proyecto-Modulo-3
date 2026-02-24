from modulos.menu import mostrar_menu
from modulos.datos_basicos import capturar_producto
from modulos.validaciones import validar_producto
from modulos.gestion_datos import listar_productos

def iniciar_programa():
        inventario = []

        while True:
            opcion = mostrar_menu()
            
            if opcion == "1":
                prod = capturar_producto()
                valido, cat = validar_producto(prod["precio"], prod["cantidad"])
            
                if valido:
                   inventario.append(prod) 
                   print(f"\n[OK]: {prod['nombre']} agregado al inventario.")
            
                elif opcion == "2":
                    listar_productos(inventario)

                elif opcion == "3":
                    print("Cerrando el sistema... ¡Hasta pronto!")
                    break 
        
                else:
                    print("Opción no válida, intente de nuevo.")
                    continue

if __name__ == "__main__":
    iniciar_programa()
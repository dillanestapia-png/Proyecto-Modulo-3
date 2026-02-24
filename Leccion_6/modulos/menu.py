def mostrar_menu_principal(usuario="Invitado"):
   
    print(f"\n{'='*40}")
    print(f" BIENVENIDO AL SISTEMA: {usuario.upper()} ")
    print(f"{'='*40}")
    print("1. Registrar nuevo producto")
    print("2. Ver inventario y reportes")
    print("3. Buscar producto por ID")
    print("4. Salir")
    print(f"{'='*40}")
    
    opcion = input("Seleccione una opción: ")
    return opcion

def solicitar_id():
    """Función simple para captura de ID."""
    return input("\nIngrese el ID único del producto: ")

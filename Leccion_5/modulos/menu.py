def mostrar_menu(rol_actual):
    
    print(f"\n{'='*30}")
    print(f" SESIÓN ACTIVA: {rol_actual} ")
    print(f"{'='*30}")
    print("1. Registrar nuevo producto")
    print("2. Ver inventario completo")
    print("3. Buscar producto por ID")
    print("4. Salir")
    print(f"{'='*30}")
    
    opcion = input("Seleccione una opción: ")
    return opcion

def seleccionar_rol(roles_disponibles):
    
    print("\n--- ROLES DISPONIBLES EN EL SISTEMA ---")
    
    for i, rol in enumerate(roles_disponibles):
        print(f"{i + 1}. {rol}")
        
    try:
        idx = int(input("\nSeleccione el número de su rol: ")) - 1
        
        return roles_disponibles[idx]
    except (ValueError, IndexError):
        print("[AVISO]: Selección inválida. Entrando como 'Invitado' por defecto.")
        return roles_disponibles[2] # Invitado
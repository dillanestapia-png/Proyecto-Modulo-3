# PROYECTO: SISTEMA DE GESTIÓN DE PRODUCTOS LECCION 1

def main():
    empresa = "Tech Solutions"
    version = 1.0

    print(f"SISTEMA: {empresa}")
    print(f"VERSION: {version}")
    print(f"{'='*35}\n")

    usuario = input("Ingrese nombre del operador: ")
    print(f"\nHola {usuario}, el entorno de Python está listo para el proyecto.")

if __name__ == "__main__":
    main()
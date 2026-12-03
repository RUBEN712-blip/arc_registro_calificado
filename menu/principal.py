# =====================================================================
# ARCHIVO: menu/principal.py
# DESCRIPCIÓN: Menú de arranque del sistema.
# =====================================================================
import usuarios.acciones_usuarios as acciones_usuarios

def iniciar():
    print("\n=======================================================")
    print("   SISTEMA DE GESTIÓN DE REGISTROS CALIFICADOS - ARC   ")
    print("=======================================================")
    
    print("""
    Acciones disponibles:
        1. Registrarse en el sistema
        2. Iniciar sesión
        
    """)

    hazEl = acciones_usuarios.Acciones()
    accion = input("¿Qué quieres hacer? (1 o 2  ): ").strip()

    if accion == "1":
        hazEl.registro()
    elif accion == "2":
        hazEl.login()
    
    else:
        print("\n❌ Opción no válida.")
        iniciar()
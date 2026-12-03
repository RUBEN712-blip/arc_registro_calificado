# =====================================================================
# ARCHIVO: usuarios/acciones_usuarios.py
# DESCRIPCIÓN: Controla los menús de Registro, Login y los menús internos.
# =====================================================================
from usuarios import modelo_usuarios as modelo
from utilidades import fechas as fecha

class Acciones:

    def registro(self):
        print("\nOk!! Vamos a registrarte en el sistema...")
        nombres = input("¿Cuál es tu nombre?: ")
        apellidos = input("¿Cuáles son tus apellidos?: ")
        correo = input("Digita tu email: ")
        contrasena = input("Digita tu contraseña: ")

        lista = modelo.Usuario()

        # ------ SELECCIÓN DE ROL ------
        print("\n---------- ROLES DISPONIBLES ----------")
        roles = lista.listarRoles()
        for rol in roles:
            print(f"{rol[0]}. {rol[1]}")
        rol_id = input("Digita el número de tu rol: ")

        # ------ LÓGICA INTELIGENTE PARA EL CARGO ------
        cargo_id = None
        if rol_id not in ["7", "12", "13"]:
            print("\n---------- CARGOS ----------")
            cargos = lista.listarCargos()
            for cargo in cargos:
                print(f"{cargo[0]}. {cargo[1]}")
            cargo_id = input("Digita el número de tu cargo: ")

        # ------ NUEVO FLUJO: REGIONAL Y CENTRO ------
        print("\n---------- REGIONALES DISPONIBLES ----------")
        regionales = lista.listarRegionales()
        for reg in regionales:
            print(f"{reg[0]}. {reg[1]}")
        
        regional_id = input("Digita el número de la regional: ")

        print("\n---------- CENTROS DE ESA REGIONAL ----------")
        centros = lista.listarCentrosPorRegional(regional_id)
        
        if len(centros) == 0:
            print("❌ No hay centros registrados en esta regional.")
            return 
            
        for centro in centros:
            print(f"{centro[0]}. {centro[1]}")
            
        centro_id = input("Digita el número de tu centro: ")

        # ------ GUARDAR EN BASE DE DATOS ------
        usuario = modelo.Usuario(nombres, apellidos, correo, contrasena, rol_id, cargo_id, centro_id)
        registro = usuario.registrar()

        if registro[0] >= 1:
            print(f"\n✅ ¡Perfecto {registro[1].nombres}, te has registrado exitosamente!")
            print(f"Tu correo de acceso es: {registro[1].correoInstitucional}")
        else:
            print("\n❌ No te has registrado correctamente.")

    def login(self):
        print("\nVale!! Identifícate en el sistema...")
        correo = input("Digita tu email: ")
        contrasena = input("Digita tu contraseña: ")

        usuario = modelo.Usuario("", "", correo, contrasena)
        login = usuario.identificar()

        if login is not None:
            self.bienvenida(login)
            
            # Lógica de roles
            if login[3] == 7: 
                self.menuAseguramiento(login)
            else:
                self.menuEvaluador(login)
        else:
            print("\n❌ Correo o contraseña incorrectos")

    def bienvenida(self, usuario):
        datos = modelo.Usuario("", "", "", "", usuario[3], None, usuario[5])
        rol = datos.buscarRol()
        centro = datos.buscarCentro()

        print("\n" + "*"*55)
        print(f"👋 ¡Bienvenid@ al sistema!")
        print(f"Nombre: {usuario[1]} {usuario[2]}")
        print(f"Rol: {rol[1]}")
        print(f"Centro: {centro[0]}")
        print(f"Regional: {centro[1]}")
        print(f"Fecha de ingreso: {fecha.fechaHoy()}")
        print("*"*55)

    # AQUÍ ESTÁ LA FUNCIÓN CON LOS ESPACIOS CORREGIDOS
    def menuAseguramiento(self, usuario):
        from programas import acciones_programas
        from autoevaluaciones import acciones_autoevaluaciones
        
        print("\n--- MENÚ DE ASEGURAMIENTO DE CALIDAD ---")
        print("1. Crear Registro Calificado (Programa)")
        print("2. Abrir Autoevaluación")
        print("0. Cerrar sesión")
        
        accion = input("\nElige una opción: ")
        
        if accion == "1":
            acciones_prog = acciones_programas.AccionesPrograma()
            # Le pasamos el usuario para que sepa su centro automáticamente
            acciones_prog.crearRegistroCalificado(usuario) 
            self.menuAseguramiento(usuario) 
        elif accion == "2":
            acciones_auto = acciones_autoevaluaciones.AccionesAutoevaluacion()
            acciones_auto.abrirAutoevaluacion(usuario)
            self.menuAseguramiento(usuario)
        elif accion == "0" or accion.lower() == "salir":
            print(f"\nOk, hasta pronto!!!...")
            exit()
        else:
            print("\n🚧 Opción no válida.")
            self.menuAseguramiento(usuario)

    def menuEvaluador(self, usuario):
        print("\n--- MENU PRINCIPAL ---")
        print("1. Calificar evidencias")
        print("0. Cerrar sesión")
        
        accion = input("\nElige una opción: ")
        
        if accion == "0" or accion.lower() == "salir":
            print(f"\nOk, hasta pronto!!!...")
            exit()
        elif accion == "1":
            print("\n--- Calificar evidencias ---")
            print("No hay autoevaluaciones creadas")
            self.menuEvaluador(usuario)
        else:
            print("\nOpción no válida")
            self.menuEvaluador(usuario)
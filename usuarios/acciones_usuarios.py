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
        
        for index, rol in enumerate(roles, start=1):
            print(f"{index}. {rol[1]}")
            
        try:
            opcion_rol = int(input("\nDigita el número de tu rol: "))
            if opcion_rol < 1 or opcion_rol > len(roles):
                print("❌ Opción inválida.")
                return
            rol_id = roles[opcion_rol - 1][0]
        except ValueError:
            print("❌ Debes ingresar un número válido.")
            return

        # ------ LÓGICA INTELIGENTE PARA EL CARGO ------
        cargo_id = None
        if str(rol_id) not in ["7", "20", "12", "13"]:
            print("\n---------- CARGOS ----------")
            cargos = lista.listarCargos()
            for index, cargo in enumerate(cargos, start=1):
                print(f"{index}. {cargo[1]}")
            
            try:
                opcion_cargo = int(input("Digita el número de tu cargo: "))
                if 1 <= opcion_cargo <= len(cargos):
                    cargo_id = cargos[opcion_cargo - 1][0]
            except ValueError:
                print("❌ Cargo inválido, se dejará en blanco.")

        # ------ SELECCIÓN DE REGIONAL Y CENTRO ------
        print("\n---------- REGIONALES DISPONIBLES ----------")
        regionales = lista.listarRegionales()
        for index, reg in enumerate(regionales, start=1):
            print(f"{index}. {reg[1]}")
        
        try:
            opcion_reg = int(input("Digita el número de la regional: "))
            if opcion_reg < 1 or opcion_reg > len(regionales):
                print("❌ Opción inválida.")
                return
            regional_id = regionales[opcion_reg - 1][0]
        except ValueError:
            print("❌ Debes ingresar un número válido.")
            return

        print("\n---------- CENTROS DE ESA REGIONAL ----------")
        centros = lista.listarCentrosPorRegional(regional_id)
        
        if len(centros) == 0:
            print("❌ No hay centros registrados en esta regional.")
            return 
            
        for index, centro in enumerate(centros, start=1):
            print(f"{index}. {centro[1]}")
            
        try:
            opcion_centro = int(input("Digita el número de tu centro: "))
            if opcion_centro < 1 or opcion_centro > len(centros):
                print("❌ Opción inválida.")
                return
            centro_id = centros[opcion_centro - 1][0]
        except ValueError:
            print("❌ Debes ingresar un número válido.")
            return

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
            
            if login[3] == 7: 
                self.menuAseguramientoRegional(login)
            elif login[3] == 20:
                self.menuDireccionGeneral(login)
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

    # =================================================================
    # MENÚ PARA DIRECCIÓN GENERAL (Rol 20)
    # =================================================================
    def menuDireccionGeneral(self, usuario):
        from programas import acciones_programas
        
        print("\n--- ASEGURAMIENTO DE CALIDAD - DIRECCIÓN GENERAL ---")
        print("1. Cargar Nuevo Programa de Formación")
        print("2. Listar Programas del Catálogo")
        print("0. Cerrar sesión")
        
        accion = input("\nElige una opción: ")
        
        if accion == "1":
            acciones_prog = acciones_programas.AccionesPrograma()
            acciones_prog.crearProgramaNacional()
            self.menuDireccionGeneral(usuario)
        elif accion == "2":
            acciones_prog = acciones_programas.AccionesPrograma()
            acciones_prog.listarProgramasNacional()
            self.menuDireccionGeneral(usuario)
        elif accion == "0" or accion.lower() == "salir":
            print(f"\nOk, hasta pronto!!!...")
            exit()
        else:
            print("\n🚧 Opción no válida.")
            self.menuDireccionGeneral(usuario)

    # =================================================================
    # MENÚ PARA ASEGURAMIENTO REGIONAL (Rol 7)
    # =================================================================
    def menuAseguramientoRegional(self, usuario):
        from programas import acciones_programas
        from autoevaluaciones import acciones_autoevaluaciones
        from calificaciones import acciones_calificaciones
        from evidencias import acciones_evidencias
        
        print("\n--- ASEGURAMIENTO DE CALIDAD REGIONAL ---")
        print("1. Agregar Registro Calificado")
        print("2. Crear Autoevaluación Programa de Formación")
        print("3. Renovación RC (En construcción)")
        print("4. Calificar Evidencias")
        print("5. Cargar Evidencias de la Autoevaluación") # <-- Nombre cambiado
        print("6. Consultar Resultados de la Autoevaluación") # <-- Nombre cambiado
        print("0. Cerrar sesión")
        
        accion = input("\nElige una opción: ")
        
        if accion == "1":
            acciones_prog = acciones_programas.AccionesPrograma()
            acciones_prog.crearRegistroCalificado(usuario) 
            self.menuAseguramientoRegional(usuario) 
        elif accion == "2":
            acciones_auto = acciones_autoevaluaciones.AccionesAutoevaluacion()
            acciones_auto.abrirAutoevaluacion(usuario)
            self.menuAseguramientoRegional(usuario)
        elif accion == "3":
            print("\n🚧 Módulo de Renovación en construcción...")
            self.menuAseguramientoRegional(usuario)
        elif accion == "4":
            acciones_cal = acciones_calificaciones.AccionesCalificacion()
            acciones_cal.calificarEvidencias(usuario)
            self.menuAseguramientoRegional(usuario)
        elif accion == "5":
            acciones_ev = acciones_evidencias.AccionesEvidencia()
            acciones_ev.cargarEvidencias(usuario)
            self.menuAseguramientoRegional(usuario)
        elif accion == "6":
            acciones_cal = acciones_calificaciones.AccionesCalificacion()
            acciones_cal.verReporteFinal()
            self.menuAseguramientoRegional(usuario)
        elif accion == "0" or accion.lower() == "salir":
            print(f"\nOk, hasta pronto!!!...")
            exit()
        else:
            print("\n🚧 Opción no válida.")
            self.menuAseguramientoRegional(usuario)

    # =================================================================
    # MENÚ PARA OTROS ROLES (Evaluadores, Aprendices, Instructores)
    # =================================================================
    def menuEvaluador(self, usuario):
        from calificaciones import acciones_calificaciones

        print("\n--- MENU PRINCIPAL - EVALUADOR ---")
        print("1. Calificar evidencias")
        print("0. Cerrar sesión")
        
        accion = input("\nElige una opción: ")
        
        if accion == "0" or accion.lower() == "salir":
            print(f"\nOk, hasta pronto!!!...")
            exit()
        elif accion == "1":
            acciones_cal = acciones_calificaciones.AccionesCalificacion()
            acciones_cal.calificarEvidencias(usuario)
            self.menuEvaluador(usuario)
        else:
            print("\nOpción no válida")
            self.menuEvaluador(usuario)
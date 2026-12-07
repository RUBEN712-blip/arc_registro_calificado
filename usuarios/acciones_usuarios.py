# =====================================================================
# ARCHIVO: usuarios/acciones_usuarios.py
# DESCRIPCIÓN: Controla los menús de Registro, Login y los menús internos.
# =====================================================================
from usuarios import modelo_usuarios as modelo
from utilidades import fechas as fecha
import getpass

class Acciones:

    def registro(self):
        print("\nOk!! Vamos a registrarte en el sistema...")
        nombres = input("¿Cuál es tu nombre?: ")
        apellidos = input("¿Cuáles son tus apellidos?: ")
        correo = input("Digita tu email: ")
        contrasena = input("Digita tu contraseña: ")

        lista = modelo.Usuario()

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

    # --- ACTUALIZADO: Acepta el tipo de perfil del menú de inicio ---
    def login(self, tipo_perfil=""):
        print("\nVale!! Identifícate en el sistema...")
        correo = input("Digita tu email: ")
        contrasena = input("Digita tu contraseña: ")

        usuario = modelo.Usuario("", "", correo, contrasena)
        login = usuario.identificar()

        if login is not None:
            rol_id = login[3]
            
            # Validación de seguridad si se elige un perfil específico
            if tipo_perfil == "1" and rol_id != 20:
                print("\n❌ Error: No tienes permisos de Dirección General.")
                return
            elif tipo_perfil == "2" and rol_id != 7:
                print("\n❌ Error: No tienes permisos de Aseguramiento Regional.")
                return
            elif tipo_perfil == "3" and rol_id in [7, 20]:
                print("\n❌ Error: Ingresa por la opción de Aseguramiento, no como Evaluador.")
                return

            self.bienvenida(login)
            
            # Enrutamiento
            if rol_id == 20:
                self.menuDireccionGeneral(login)
            elif rol_id == 7:
                self.menuAseguramientoRegional(login)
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
        
        print("\n--- ASEGURAMIENTO DE LA CALIDAD (DIRECCIÓN GENERAL) ---")
        print("1. Cargar Catálogo Nacional de Programas (Importar solo Excel )")
        print("2. Listar Catálogo Nacional de Programas Tecnológicos")
        print("3. Cerrar sesión")
        
        accion = input("\nSeleccione una opción: ")
        
        if accion == "1":
            acciones_prog = acciones_programas.AccionesPrograma()
            acciones_prog.crearProgramaNacional()
            self.menuDireccionGeneral(usuario)
        elif accion == "2":
            acciones_prog = acciones_programas.AccionesPrograma()
            acciones_prog.listarProgramasNacional()
            self.menuDireccionGeneral(usuario)
        elif accion == "3" or accion.lower() == "salir":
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
        print("3. Cargar Evidencias de la Autoevaluación")
        print("4. Calificar Evidencias (Mi rol como Evaluador)")
        print("5. Consultar Resultados de la Autoevaluación")
        print("6. Gestión de Perfil y Credenciales (Entrega de Cargo)")
        print("7. Renovación RC (En construcción)")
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
            acciones_ev = acciones_evidencias.AccionesEvidencia()
            acciones_ev.cargarEvidencias(usuario)
            self.menuAseguramientoRegional(usuario)
        elif accion == "4":
            acciones_cal = acciones_calificaciones.AccionesCalificacion()
            acciones_cal.calificarEvidencias(usuario)
            self.menuAseguramientoRegional(usuario)
        elif accion == "5":
            acciones_cal = acciones_calificaciones.AccionesCalificacion()
            acciones_cal.verReporteFinal()
            self.menuAseguramientoRegional(usuario)
        elif accion == "6":
            # Opción de Auditoría / Cambio de funcionario
            print("\n--- GESTIÓN DE PERFIL (ENTREGA DE CARGO) ---")
            print("Actualiza tus credenciales para entregar la cuenta al nuevo funcionario.")
            nuevo_correo = input("Nuevo correo institucional: ")
            nueva_pass = getpass.getpass("Nueva contraseña: ")
            
            datos_user = modelo.Usuario("", "", "", "", usuario[3], None, usuario[5])
            res = datos_user.actualizarCredenciales(usuario[0], nuevo_correo, nueva_pass)
            
            if res[0] >= 1:
                print("\n✅ Credenciales actualizadas. El historial se mantiene intacto por auditoría.")
                print("Por seguridad, el sistema se cerrará.")
                exit()
            else:
                print("\n❌ Error al actualizar las credenciales.")
            self.menuAseguramientoRegional(usuario)
        elif accion == "7":
            print("\n🚧 Módulo de Renovación en construcción...")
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

        print("\n--- PANEL DE EVALUACIÓN DE EVIDENCIAS ---")
        print("1. Consultar Evidencias Pendientes por Evaluar")
        print("2. Registrar Calificación a Evidencia")
        print("3. Consultar Histórico de Evidencias Evaluadas")
        print("4. Cerrar sesión")
        
        accion = input("\nSeleccione una opción: ")
        acciones_cal = acciones_calificaciones.AccionesCalificacion()
        
        if accion == "1":
            acciones_cal.consultarPendientes(usuario)
            self.menuEvaluador(usuario)
        elif accion == "2":
            acciones_cal.calificarEvidencias(usuario)
            self.menuEvaluador(usuario)
        elif accion == "3":
            acciones_cal.consultarHistorico(usuario)
            self.menuEvaluador(usuario)
        elif accion == "4" or accion.lower() == "salir":
            print(f"\nOk, hasta pronto!!!...")
            exit()
        else:
            print("\nOpción no válida")
            self.menuEvaluador(usuario)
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
            rol_id = roles[opcion_rol - 1][0]
        except:
            print("❌ Opción inválida.")
            return

        cargo_id = None
        if str(rol_id) not in ["7", "20", "12", "13"]:
            print("\n---------- CARGOS ----------")
            cargos = lista.listarCargos()
            for index, cargo in enumerate(cargos, start=1):
                print(f"{index}. {cargo[1]}")
            try:
                opcion_cargo = int(input("Digita el número de tu cargo: "))
                cargo_id = cargos[opcion_cargo - 1][0]
            except: pass

        print("\n---------- REGIONALES DISPONIBLES ----------")
        regionales = lista.listarRegionales()
        for index, reg in enumerate(regionales, start=1):
            print(f"{index}. {reg[1]}")
        try:
            opcion_reg = int(input("Digita el número de la regional: "))
            regional_id = regionales[opcion_reg - 1][0]
        except: return

        print("\n---------- CENTROS DE ESA REGIONAL ----------")
        centros = lista.listarCentrosPorRegional(regional_id)
        for index, centro in enumerate(centros, start=1):
            print(f"{index}. {centro[1]}")
        try:
            opcion_centro = int(input("Digita el número de tu centro: "))
            centro_id = centros[opcion_centro - 1][0]
        except: return

        usuario = modelo.Usuario(nombres, apellidos, correo, contrasena, rol_id, cargo_id, centro_id)
        registro = usuario.registrar()

        if registro[0] >= 1:
            print(f"\n✅ ¡Perfecto {registro[1].nombres}, te has registrado exitosamente!")
        else:
            print("\n❌ No te has registrado correctamente.")

    def login(self, tipo_perfil=""):
        print("\nVale!! Identifícate en el sistema...")
        correo = input("Digita tu email: ")
        contrasena = input("Digita tu contraseña: ")

        usuario = modelo.Usuario("", "", correo, contrasena)
        login = usuario.identificar()

        if login is not None:
            rol_id = login[3]
            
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

    def menuDireccionGeneral(self, usuario):
        from programas import acciones_programas
        print("\n--- ASEGURAMIENTO DE LA CALIDAD (DIRECCIÓN GENERAL) ---")
        print("1. Cargar Catálogo Nacional de Programas")
        print("2. Listar Catálogo Nacional de Programas Tecnológicos")
        print("0. Cerrar sesión")
        accion = input("\nSeleccione una opción: ")
        if accion == "1":
            acciones_programas.AccionesPrograma().crearProgramaNacional()
            self.menuDireccionGeneral(usuario)
        elif accion == "2":
            acciones_programas.AccionesPrograma().listarProgramasNacional()
            self.menuDireccionGeneral(usuario)
        elif accion == "0" or accion.lower() == "salir":
            print(f"\nOk, hasta pronto!!!...")
            exit()
        else:
            print("\n🚧 Opción no válida.")
            self.menuDireccionGeneral(usuario)

    def menuAseguramientoRegional(self, usuario):
        from programas import acciones_programas
        from calificaciones import acciones_calificaciones
        from autoevaluaciones import acciones_autoevaluaciones
        from evidencias import acciones_evidencias
        
        print("\n--- ASEGURAMIENTO DE CALIDAD REGIONAL ---")
        print("1. Agregar Registro Calificado")
        print("2. Crear Autoevaluación Programa de Formación")
        print("3. Cargar Evidencias de la Autoevaluación")
        print("4. Calificar Evidencias (Mi rol como Evaluador)")
        print("5. Consultar Resultados de la Autoevaluación")
        print("6. Asignar Evaluadores Manualmente") # <-- NUEVA OPCIÓN
        print("7. Gestión de Perfil y Credenciales (Entrega de Cargo)")
        print("8. Renovación RC (En construcción)")
        print("0. Cerrar sesión")
        
        accion = input("\nElige una opción: ")
        
        if accion == "1":
            acciones_programas.AccionesPrograma().crearRegistroCalificado(usuario) 
            self.menuAseguramientoRegional(usuario) 
        elif accion == "2":
            acciones_autoevaluaciones.AccionesAutoevaluacion().abrirAutoevaluacion(usuario)
            self.menuAseguramientoRegional(usuario)
        elif accion == "3":
            acciones_evidencias.AccionesEvidencia().cargarEvidencias(usuario)
            self.menuAseguramientoRegional(usuario)
        elif accion == "4":
            acciones_calificaciones.AccionesCalificacion().calificarEvidencias(usuario)
            self.menuAseguramientoRegional(usuario)
        elif accion == "5":
            acciones_calificaciones.AccionesCalificacion().verReporteFinal()
            self.menuAseguramientoRegional(usuario)
        elif accion == "6":
            # NUEVA OPCIÓN DE ASIGNACIÓN MANUAL
            acciones_autoevaluaciones.AccionesAutoevaluacion().asignarEvaluadoresManual(usuario)
            self.menuAseguramientoRegional(usuario)
        elif accion == "7":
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
        elif accion == "8":
            print("\n🚧 Módulo de Renovación en construcción...")
            self.menuAseguramientoRegional(usuario)
        elif accion == "0" or accion.lower() == "salir":
            print(f"\nOk, hasta pronto!!!...")
            exit()
        else:
            print("\n🚧 Opción no válida.")
            self.menuAseguramientoRegional(usuario)

    def menuEvaluador(self, usuario):
        from calificaciones import acciones_calificaciones

        print("\n--- PANEL DE EVALUACIÓN DE EVIDENCIAS ---")
        print("1. Consultar Evidencias Pendientes por Evaluar")
        print("2. Registrar Calificación a Evidencia")
        print("3. Consultar Histórico de Evidencias Evaluadas")
        print("0. Cerrar sesión")
        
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
        elif accion == "0" or accion.lower() == "salir":
            exit()
        else:
            self.menuEvaluador(usuario)
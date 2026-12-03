# =====================================================================
# ARCHIVO: usuarios/acciones_usuarios.py
# DESCRIPCIÓN: Controla los menús de Registro y Login.
# =====================================================================
import usuarios.modelo_usuarios as modelo
import utilidades.fechas as fecha

class Acciones:

    def registro(self):
        print("\nOk!! Vamos a registrarte en el sistema...")
        # Cambiamos a nombres en plural y correoInstitucional
        nombres = input("¿Cuál es tu nombre?: ")
        apellidos = input("¿Cuáles son tus apellidos?: ")
        correo = input("Digita tu email: ")
        contrasena = input("Digita tu contraseña: ")

        lista = modelo.Usuario()

        print("\n---------- ROLES DISPONIBLES ----------")
        roles = lista.listarRoles()
        for rol in roles:
            # rol[0] es idRol, rol[1] es nombreRol
            print(f"{rol[0]}. {rol[1]}")
        rol_id = input("Digita el número de tu rol: ")

        print("\n---------- CARGOS ----------")
        cargos = lista.listarCargos()
        for cargo in cargos:
            print(f"{cargo[0]}. {cargo[1]}")
        cargo_id = input("Digita el número de tu cargo (Enter para omitir): ")
        if cargo_id == "": 
            cargo_id = None

        print("\n---------- CENTROS DE FORMACIÓN ----------")
        centros = lista.listarCentros()
        for centro in centros:
            # centro[0] es id, centro[1] es nombreCentro, centro[2] es nombreRegional
            print(f"{centro[0]}. {centro[1]} - ({centro[2]})")
        centro_id = input("Digita el número de tu centro: ")

        # Enviamos los datos con los nombres correctos al modelo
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

        # La tupla devuelve: (idUsuario, nombres, apellidos, idRol, idCargo, idCentro)
        if login is not None:
            self.bienvenida(login)
            
            # Si el idRol es 7 (Aseguramiento) o 8 (Evaluador), entra a esos menús
            if login[3] == 7 or login[3] == 8: 
                self.menuAseguramiento(login)
            else:
                self.menuEvaluador(login)
        else:
            print("\n❌ Login incorrecto.")

    def bienvenida(self, usuario):
        # Pasamos el idRol y el idCentro para buscar sus nombres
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

    def menuAseguramiento(self, usuario):
        print("\n--- MENÚ DE ASEGURAMIENTO DE CALIDAD ---")
        print("1. Abrir autoevaluación")
        print("2. Salir")
        accion = input("\n¿Qué quieres hacer?: ")
        if accion == "2" or accion.lower() == "salir":
            print(f"\nOk, hasta pronto!!!...")
            exit()
        else:
            print("\n🚧 En construcción...")
            self.menuAseguramiento(usuario)

    def menuEvaluador(self, usuario):
        print("\n--- MENÚ DE EVALUADOR ---")
        print("1. Calificar evidencias")
        print("2. Salir")
        accion = input("\n¿Qué quieres hacer?: ")
        if accion == "2" or accion.lower() == "salir":
            print(f"\nOk, hasta pronto!!!...")
            exit()
        else:
            print("\n🚧 En construcción...")
            self.menuEvaluador(usuario)
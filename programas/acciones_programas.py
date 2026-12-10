# =====================================================================
# ARCHIVO: programas/acciones_programas.py
# DESCRIPCIÓN: Menús interactivos para la gestión de programas y fechas.
# =====================================================================
from programas import modelo_programas as modelo
import datetime

class AccionesPrograma:

    def crearRegistroCalificado(self, usuario):
        print("\n--- CREAR NUEVO REGISTRO CALIFICADO ---")
        lista = modelo.Programa()

        print("\n--- PROGRAMAS DISPONIBLES ---")
        programas = lista.listarProgramas()
        for prog in programas:
            print(f"[{prog[1]}] {prog[2]} ({prog[3]})")
        
        codigo_programa = input("\nDigita el CÓDIGO del programa: ")
        id_programa = lista.buscarIdPorCodigo(codigo_programa)
        
        if not id_programa:
            print("❌ El código ingresado no existe en el catálogo nacional.")
            return

        id_centro = usuario[5] 
        centro_info = lista.buscarCentroPorId(id_centro)
        nombre_centro = centro_info[0] if centro_info else "Centro Desconocido"
        
        print(f"\n✅ El programa se asignará automáticamente a tu centro: {nombre_centro}")

        # ¡ELIMINAMOS LA PREGUNTA DE LA RESOLUCIÓN AQUÍ!

        # Ciclo para validar la fecha
        while True:
            fecha_input = input("Digita la fecha de inicio (Formato DD/MM/AAAA, ej. 15/01/2024): ")
            try:
                fecha_dt = datetime.datetime.strptime(fecha_input, "%d/%m/%Y")
                fecha_para_mysql = fecha_dt.strftime("%Y-%m-%d")
                break
            except ValueError:
                print("❌ Formato incorrecto o fecha inválida. Usa DD/MM/AAAA.")

        # Le pasamos el código del programa como número de resolución para que no falle el modelo
        programa = modelo.Programa(id_programa, id_centro, codigo_programa, fecha_para_mysql)
        resultado = programa.registrarRegistroCalificado()

        if resultado[0] >= 1:
            print(f"\n✅ ¡Registro creado exitosamente!")
            print(f"Código del Programa: {codigo_programa}")
            print(f"Fecha de inicio: {fecha_input}")
            print(f"Vencimiento Legal (7 años): {resultado[2]}")
            print(f"1ra Autoevaluación (2.5 años): {resultado[3]}")
            print(f"2da Autoevaluación (5 años): {resultado[4]}")
            print(f"Límite de Renovación (-367 días): {resultado[5]}")
        else:
            print(f"\n❌ Error al crear el registro: {resultado[5]}")

    # --- MENÚ DIRECCIÓN GENERAL ---
    def listarProgramasNacional(self):
        print("\n--- CATÁLOGO NACIONAL DE PROGRAMAS ---")
        lista = modelo.Programa()
        programas = lista.listarProgramas()
        for prog in programas:
            print(f"[{prog[1]}] {prog[2]} ({prog[3]}) - Modalidad: {prog[4]}")
        
    def crearProgramaNacional(self):
        print("\n--- CARGAR NUEVO PROGRAMA AL CATÁLOGO NACIONAL ---")
        codigo = input("Código del programa (ej. 228118): ")
        nombre = input("Nombre del programa: ")
        version = input("Versión del programa (ej. V1, V2): ")
        
        print("Modalidad:\n1. Presencial\n2. Virtual\n3. A Distancia")
        mod_op = input("Elige una opción: ")
        modalidad = "Presencial" if mod_op == "1" else ("Virtual" if mod_op == "2" else "A Distancia")
        
        oferta = "Regular"
        nivel = "Tecnólogo" 
        
        try:
            duracion = int(input("Duración en meses: "))
        except ValueError:
            duracion = 0

        lista = modelo.Programa()
        res = lista.crearPrograma(codigo, nombre, version, modalidad, oferta, nivel, duracion)
        if res[0] >= 1:
            print("\n✅ Programa creado exitosamente en el catálogo nacional.")
        else:
            print(f"\n❌ Error (¿El código ya existe?): {res[1]}")
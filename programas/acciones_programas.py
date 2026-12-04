# =====================================================================
# ARCHIVO: programas/acciones_programas.py
# =====================================================================
from programas import modelo_programas as modelo

class AccionesPrograma:

    # --- MENÚ REGIONAL ---
    def crearRegistroCalificado(self, usuario):
        print("\n--- CREAR NUEVO REGISTRO CALIFICADO ---")
        lista = modelo.Programa()

        print("\n--- PROGRAMAS DISPONIBLES ---")
        programas = lista.listarProgramas()
        for prog in programas:
            print(f"{prog[0]}. {prog[1]} ({prog[2]}) - {prog[3]} - Oferta: {prog[4]}")
        
        id_programa = input("Digita el ID del programa: ")

        id_centro = usuario[5] 
        centro_info = lista.buscarCentroPorId(id_centro)
        nombre_centro = centro_info[0] if centro_info else "Centro Desconocido"
        
        print(f"\n✅ El programa se asignará automáticamente a tu centro: {nombre_centro}")

        numero_res = input("\nDigita el número de resolución (Ej. 1234 de 2024): ")
        print("\nUsa el formato AAAA-MM-DD (Ejemplo: 2024-05-20)")
        fecha_ini = input("Digita la fecha de inicio del programa: ")

        programa = modelo.Programa(id_programa, id_centro, numero_res, fecha_ini)
        resultado = programa.registrarRegistroCalificado()

        if resultado[0] >= 1:
            print(f"\n✅ ¡Registro creado exitosamente!")
            print(f"Fecha de inicio: {fecha_ini}")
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
            print(f"ID: {prog[0]} | {prog[1]} ({prog[2]}) - {prog[3]} - Oferta: {prog[4]}")
        
    def crearProgramaNacional(self):
        print("\n--- CREAR PROGRAMA NACIONAL ---")
        nombre = input("Nombre del programa: ")
        version = input("Versión (ej. V1): ")
        
        print("Modalidad:\n1. Presencial\n2. Virtual\n3. A Distancia")
        mod_op = input("Elige (1-3): ")
        modalidad = "Presencial" if mod_op == "1" else ("Virtual" if mod_op == "2" else "A Distancia")
        
        oferta = input("Oferta (ej. Regular, Especial): ")
        nivel = input("Nivel (ej. Tecnólogo): ")
        
        try:
            duracion = int(input("Duración en meses (ej. 27): "))
        except:
            duracion = 0

        lista = modelo.Programa()
        res = lista.crearPrograma(nombre, version, modalidad, oferta, nivel, duracion)
        if res[0] >= 1:
            print("\n✅ Programa creado exitosamente en el catálogo nacional.")
        else:
            print(f"\n❌ Error: {res[1]}")

    def actualizarProgramaNacional(self):
        print("\n--- ACTUALIZAR PROGRAMA ---")
        id_prog = input("Digita el ID del programa a actualizar: ")
        nueva_version = input("Digita la nueva versión (ej. V2): ")
        
        lista = modelo.Programa()
        res = lista.actualizarVersion(id_prog, nueva_version)
        if res[0] >= 1:
            print("\n✅ Versión actualizada correctamente.")
        else:
            print(f"\n❌ Error: {res[1]}")
# =====================================================================
# ARCHIVO: programas/acciones_programas.py
# DESCRIPCIÓN: Menús interactivos para la gestión de programas.
# =====================================================================
from programas import modelo_programas as modelo

class AccionesPrograma:

    # Ahora recibimos el parámetro 'usuario' para saber quién está logueado
    def crearRegistroCalificado(self, usuario):
        print("\n--- CREAR NUEVO REGISTRO CALIFICADO ---")
        lista = modelo.Programa()

        # 1. Mostrar Programas disponibles
        print("\n--- PROGRAMAS DISPONIBLES ---")
        programas = lista.listarProgramas()
        for prog in programas:
            print(f"{prog[0]}. {prog[1]} ({prog[2]}) - {prog[3]} - Oferta: {prog[4]}")
        
        id_programa = input("Digita el ID del programa: ")

        # 2. ASIGNACIÓN AUTOMÁTICA DEL CENTRO
        # El usuario[5] es el idCentroF_fk que traemos del login
        id_centro = usuario[5] 
        
        # Buscamos el nombre del centro para mostrarlo en pantalla
        centro_info = lista.buscarCentroPorId(id_centro)
        nombre_centro = centro_info[0] if centro_info else "Centro Desconocido"
        
        print(f"\n✅ El programa se asignará automáticamente a tu centro: {nombre_centro}")

        # 3. Pedir número de resolución y fecha
        numero_res = input("\nDigita el número de resolución (Ej. 1234 de 2024): ")
        
        print("\nUsa el formato AAAA-MM-DD (Ejemplo: 2024-05-20)")
        fecha_ini = input("Digita la fecha de inicio del programa: ")

        # 4. Crear el objeto y mandarlo a guardar
        programa = modelo.Programa(id_programa, id_centro, numero_res, fecha_ini)
        resultado = programa.registrarRegistroCalificado()

        # 5. Mostrar el resultado en pantalla con las nuevas alertas
        if resultado[0] >= 1:
            print(f"\n✅ ¡Registro creado exitosamente!")
            print(f"Fecha de inicio: {fecha_ini}")
            print(f"Vencimiento Legal (7 años): {resultado[2]}")
            print(f"1ra Autoevaluación (2.5 años): {resultado[3]}")
            print(f"2da Autoevaluación (5 años): {resultado[4]}")
            print(f"Límite de Renovación (6 años): {resultado[5]}")
        else:
            print(f"\n❌ Error al crear el registro: {resultado[5]}")
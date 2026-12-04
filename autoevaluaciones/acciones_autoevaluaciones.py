# =====================================================================
# ARCHIVO: autoevaluaciones/acciones_autoevaluaciones.py
# DESCRIPCIÓN: Menús para abrir autoevaluaciones y asignar evaluadores.
# =====================================================================
from autoevaluaciones import modelo_autoevaluaciones as modelo

class AccionesAutoevaluacion:

    def abrirAutoevaluacion(self, usuario):
        print("\n--- ABRIR AUTOEVALUACIÓN ---")
        lista = modelo.Autoevaluacion()

        print("\n--- PROGRAMAS CON REGISTRO CALIFICADO ---")
        registros = lista.listarRegistrosCalificados()
        
        if len(registros) == 0:
            print("❌ No hay registros calificados creados aún. Debes crear uno primero.")
            return

        for reg in registros:
            print(f"{reg[0]}. {reg[1]} (Vence: {reg[2]})")
        
        id_registro = input("\nDigita el ID del registro que quieres autoevaluar: ")
        id_centro_usuario = usuario[5] 

        evaluacion = modelo.Autoevaluacion(id_registro, usuario[0], id_centro_usuario)
        resultado = evaluacion.crearAutoevaluacion()

        if resultado[0] >= 1:
            # Quitamos el mensaje de "El sistema ha cargado..." para que sea más limpio
            print(f"\n✅ Autoevaluación ID {resultado[1]} abierta correctamente.")
            
            # Llamamos al menú de asignación pasando el ID de la evaluación
            self.menuAsignacion(resultado[1])
        else:
            print(f"\n❌ Error al abrir la autoevaluación: {resultado[1]}")

    def menuAsignacion(self, id_evaluacion):
        print("\n--- ASIGNACIÓN DE EVALUADORES ---")
        lista = modelo.Autoevaluacion()
        
        # 1. Mostrar los ítems de forma enumerada (1, 2, 3...)
        items = lista.listarItemsEvaluacion(id_evaluacion)
        
        print("\n--- EVIDENCIAS DISPONIBLES PARA EVALUAR ---")
        for index, item in enumerate(items[:5], start=1):
            # item[2] es el nombre del ítem. Cortamos el texto a 60 letras.
            print(f"{index}. {item[2][:60]}...")
            
        try:
            opcion = int(input("\nSelecciona el número de la evidencia a evaluar: "))
            if opcion < 1 or opcion > len(items[:5]):
                print("❌ Opción fuera de rango.")
                return
            
            # Rescatamos el ID real de la base de datos usando el índice
            id_evaluacion_item = items[opcion - 1][0]
        except ValueError:
            print("❌ Debes ingresar un número válido.")
            return

        # 2. Mostrar usuarios disponibles
        usuarios = lista.listarUsuariosParaEvaluar()
        print("\n--- USUARIOS DISPONIBLES ---")
        for u in usuarios:
            print(f"{u[0]}. {u[1]} {u[2]} (Rol ID: {u[3]})")

        # 3. Lógica de asignación con validación (que no se queden en blanco)
        print("\nREGLA: El Evaluador 1 es el RESPONSABLE DIRECTO de la evidencia.")
        evaluador1 = input("Digita el ID del Evaluador 1 (Responsable): ").strip()
        
        print("\nREGLA: Los Evaluadores 2, 3 y 4 son PARES (Instructores, Aprendices, etc).")
        evaluador2 = input("Digita el ID del Evaluador 2: ").strip()
        evaluador3 = input("Digita el ID del Evaluador 3: ").strip()
        evaluador4 = input("Digita el ID del Evaluador 4: ").strip()

        if not all([evaluador1, evaluador2, evaluador3, evaluador4]):
            print("\n❌ Error: No puedes dejar campos vacíos. Intenta de nuevo.")
            return

        # 4. Guardar en la base de datos
        res1 = lista.asignarEvaluador(id_evaluacion_item, evaluador1, 1)
        res2 = lista.asignarEvaluador(id_evaluacion_item, evaluador2, 0)
        res3 = lista.asignarEvaluador(id_evaluacion_item, evaluador3, 0)
        res4 = lista.asignarEvaluador(id_evaluacion_item, evaluador4, 0)

        # 5. Verificar resultados (si alguno falla, es porque el ID no existe o está repetido)
        if res1[0] >= 1 and res2[0] >= 1 and res3[0] >= 1 and res4[0] >= 1:
            print("\n✅ ¡Los 4 evaluadores han sido asignados correctamente a la evidencia!")
            print("El Evaluador 1 ha sido marcado como Responsable Principal.")
        else:
            print("\n❌ Hubo un error al asignar.")
            print(f"Detalle: {res1[1] if res1[0] == 0 else 'Revisa los IDs ingresados.'}")
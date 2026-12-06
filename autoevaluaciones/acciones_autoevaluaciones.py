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

        # Numeramos la lista del 1 al N visualmente
        for index, reg in enumerate(registros, start=1):
            print(f"{index}. {reg[1]} (Vence: {reg[2]})")
        
        try:
            opcion = int(input("\nSelecciona el número del registro que quieres autoevaluar: "))
            if opcion < 1 or opcion > len(registros):
                print("❌ Opción fuera de rango.")
                return
            
            # Rescatamos el ID real de la base de datos
            id_registro = registros[opcion - 1][0]
        except ValueError:
            print("❌ Debes ingresar un número válido.")
            return

        id_centro_usuario = usuario[5] 

        evaluacion = modelo.Autoevaluacion(id_registro, usuario[0], id_centro_usuario)
        resultado = evaluacion.crearAutoevaluacion()

        if resultado[0] >= 1:
            print(f"\n✅ Autoevaluación ID {resultado[1]} abierta correctamente.")
            
            # Llamamos al menú de asignación pasando el ID de la evaluación
            self.menuAsignacion(resultado[1], id_centro_usuario)
        else:
            print(f"\n❌ Error al abrir la autoevaluación: {resultado[1]}")

    def menuAsignacion(self, id_evaluacion, id_centro):
        print("\n--- ASIGNACIÓN DE EVALUADORES ---")
        lista = modelo.Autoevaluacion()
        
        print("El sistema está asignando automáticamente a los evaluadores según la matriz oficial del SENA...")
        
        asignados = lista.asignarEvaluadoresAutomatico(id_evaluacion, id_centro)
        
        if asignados > 0:
            print(f"\n✅ ¡Se han asignado {asignados} evaluadores exitosamente a las evidencias!")
        else:
            print("\n⚠️ No se pudieron asignar evaluadores. Verifica que existan usuarios registrados con los roles requeridos en tu centro.")
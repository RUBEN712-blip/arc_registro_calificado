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
            print("No hay registros calificados creados aún. Debes crear uno primero.")
            return

        for index, reg in enumerate(registros, start=1):
            print(f"{index}. {reg[1]} (Vence: {reg[2]})")
        
        try:
            opcion = int(input("\nSelecciona el número del registro que quieres autoevaluar: "))
            if opcion < 1 or opcion > len(registros):
                print("Opción fuera de rango.")
                return
            id_registro = registros[opcion - 1][0]
        except ValueError:
            print("Debes ingresar un número válido.")
            return

        id_centro_usuario = usuario[5] 

        evaluacion = modelo.Autoevaluacion(id_registro, usuario[0], id_centro_usuario)
        resultado = evaluacion.crearAutoevaluacion()

        if resultado[0] >= 1:
            print(f"\nAutoevaluación ID {resultado[1]} abierta correctamente.")
            self.menuAsignacion(resultado[1], id_centro_usuario)
        else:
            print(f"\nError al abrir la autoevaluación: {resultado[1]}")

    def menuAsignacion(self, id_evaluacion, id_centro):
        print("\n--- ASIGNACIÓN DE EVALUADORES ---")
        lista = modelo.Autoevaluacion()
        
        resultado = lista.asignarEvaluadoresAutomatico(id_evaluacion, id_centro)
        asignados = resultado["asignados"]
        items_procesados = resultado["items_procesados"]
        
        if asignados > 0:
            print(f"Asignación completada. Se asignaron {asignados} evaluadores a {items_procesados} evidencias (ítems).")
            print("Si faltan evaluadores por asignar, verifica que existan usuarios con los roles requeridos en tu centro.")
        else:
            print("No se pudo asignar a ningún evaluador.")
            print("Revisa que los ítems tengan roles configurados en la matriz o que existan los usuarios necesarios en tu centro.")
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
            print(f"\n✅ ¡Autoevaluación abierta exitosamente!")
            print(f"El sistema ha cargado automáticamente las 9 condiciones y los 41 ítems.")
            print(f"ID de la Autoevaluación: {resultado[1]}")
            
            # Ahora llamamos al menú de asignación
            self.menuAsignacion(resultado[1])
        else:
            print(f"\n❌ Error al abrir la autoevaluación: {resultado[1]}")

    def menuAsignacion(self, id_evaluacion):
        print("\n--- ASIGNACIÓN DE EVALUADORES ---")
        print("Recuerda: Mínimo 4 evaluadores por ítem. El Evaluador 1 es el Responsable Directo.")
        
        # Aquí, en un sistema real, buscaríamos los ítems de esta evaluación.
        # Para el simulador, pediremos el ID del ítem de la tabla evaluacion_item.
        print("\nPara esta prueba, simulemos que asignamos evaluadores a un ítem.")
        
        lista = modelo.Autoevaluacion()
        usuarios = lista.listarUsuariosParaEvaluar()
        
        print("\n--- USUARIOS DISPONIBLES ---")
        for u in usuarios:
            # u[0]=ID, u[1]=Nombre, u[2]=Apellido, u[3]=Rol
            print(f"{u[0]}. {u[1]} {u[2]} (Rol ID: {u[3]})")

        # (En el siguiente paso programaremos la lógica completa para seleccionar un ítem de la evaluación)
        print("\n🚧 Lógica de asignación en construcción (Siguiente paso)...")
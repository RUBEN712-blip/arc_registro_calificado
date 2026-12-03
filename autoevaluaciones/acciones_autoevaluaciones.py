# =====================================================================
# ARCHIVO: autoevaluaciones/acciones_autoevaluaciones.py
# DESCRIPCIÓN: Menús interactivos para abrir autoevaluaciones.
# =====================================================================
from autoevaluaciones import modelo_autoevaluaciones as modelo

class AccionesAutoevaluacion:

    def abrirAutoevaluacion(self, usuario):
        print("\n--- ABRIR AUTOEVALUACIÓN ---")
        lista = modelo.Autoevaluacion()

        # 1. Mostrar los registros calificados que ya fueron creados
        print("\n--- PROGRAMAS CON REGISTRO CALIFICADO ---")
        registros = lista.listarRegistrosCalificados()
        
        if len(registros) == 0:
            print("❌ No hay registros calificados creados aún. Debes crear uno primero.")
            return

        for reg in registros:
            # reg[0] = idRegistro, reg[1] = nombrePrograma, reg[2] = fechaVencimiento
            print(f"{reg[0]}. {reg[1]} (Vence: {reg[2]})")
        
        id_registro = input("\nDigita el ID del registro que quieres autoevaluar: ")
        
        # Aquí tomamos el centro del usuario que está logueado (usuario[5] es el idCentro)
        id_centro_usuario = usuario[5] 

        # 2. Crear la autoevaluación en la base de datos
        evaluacion = modelo.Autoevaluacion(id_registro, usuario[0], id_centro_usuario)
        resultado = evaluacion.crearAutoevaluacion()

        if resultado[0] >= 1:
            print(f"\n✅ ¡Autoevaluación abierta exitosamente!")
            print(f"El sistema ha cargado automáticamente las 9 condiciones y las evidencias.")
            print(f"ID de la Autoevaluación: {resultado[1]}")
        else:
            print(f"\n❌ Error al abrir la autoevaluación: {resultado[1]}")
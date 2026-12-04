# =====================================================================
# ARCHIVO: calificaciones/acciones_calificaciones.py
# =====================================================================
from calificaciones import modelo_calificaciones as modelo

class AccionesCalificacion:

    def calificarEvidencias(self, usuario):
        print("\n--- CALIFICAR EVIDENCIAS ---")
        lista = modelo.Calificacion(usuario[0])
        pendientes = lista.listarEvidenciasPendientes()

        if len(pendientes) == 0:
            print("🎉 ¡No tienes evidencias pendientes por calificar!")
            return

        print("\n--- EVIDENCIAS ASIGNADAS A TU PERFIL ---")
        for index, ev in enumerate(pendientes, start=1):
            rol_texto = "RESPONSABLE DIRECTO" if ev[3] == 1 else "PAR"
            print(f"\n{index}. [{rol_texto}] Condición: {ev[2]}")
            print(f"   Evidencia: {ev[1][:70]}...")
            
        try:
            opcion = int(input("\nSelecciona el número de la evidencia a calificar (0 para salir): "))
            if opcion == 0:
                return
            if opcion < 1 or opcion > len(pendientes):
                print("❌ Opción fuera de rango.")
                return
            evidencia_seleccionada = pendientes[opcion - 1]
            id_eval_item = evidencia_seleccionada[0]
        except ValueError:
            print("❌ Debes ingresar un número.")
            return

        print(f"\nCalificando: {evidencia_seleccionada[1][:50]}...")
        try:
            nota = float(input("Digita la nota (0.0 a 5.0): "))
            if nota < 0.0 or nota > 5.0:
                print("❌ La nota debe estar entre 0.0 y 5.0")
                return
        except ValueError:
            print("❌ Nota inválida. Usa números (ej. 4.5).")
            return

        observacion = input("Escribe una observación breve (opcional): ")
        resultado = lista.guardarCalificacion(id_eval_item, nota, observacion)
        
        if resultado[0] >= 1:
            print(f"\n✅ {resultado[1]}")
        else:
            print(f"\n❌ {resultado[1]}")
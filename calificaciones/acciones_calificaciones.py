# =====================================================================
# ARCHIVO: calificaciones/acciones_calificaciones.py
# DESCRIPCIÓN: Menú interactivo para que el evaluador ponga las notas 
# y para generar el reporte final.
# =====================================================================
from calificaciones import modelo_calificaciones as modelo
from utilidades import escala

class AccionesCalificacion:

    # --- INICIO DE LA FUNCIÓN calificarEvidencias() ---
    def calificarEvidencias(self, usuario):
        print("\n--- CALIFICAR EVIDENCIAS ---")
        lista = modelo.Calificacion(usuario[0])
        pendientes = lista.listarEvidenciasPendientes()

        if len(pendientes) == 0:
            print("🎉 ¡No tienes evidencias pendientes por calificar (o aún no han subido los archivos)!")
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
        
        # --- CICLO INTERACTIVO (Regla del documento) ---
        while True:
            try:
                nota = float(input("Digita la nota (0.0 a 5.0): "))
                if nota < 0.0 or nota > 5.0:
                    print("❌ La nota debe estar entre 0.0 y 5.0. Intenta de nuevo.")
                    continue # Vuelve a preguntar
                break # Si es válida, sale del ciclo
            except ValueError:
                print("❌ Nota inválida. Usa números (ej. 4.5). Intenta de nuevo.")

        # Mostrar la escala cualitativa antes de guardar
        texto_escala = escala.obtener_escala_cualitativa(nota)
        print(f"-> Equivalencia cualitativa: {texto_escala}")

        observacion = input("Escribe una observación breve (opcional): ")
        resultado = lista.guardarCalificacion(id_eval_item, nota, observacion)
        
        if resultado[0] >= 1:
            print(f"\n✅ {resultado[1]}")
        else:
            print(f"\n❌ {resultado[1]}")
    # --- FIN DE LA FUNCIÓN calificarEvidencias() ---

    # --- INICIO DE LA FUNCIÓN verReporteFinal() ---
    def verReporteFinal(self):
        print("\n--- REPORTE FINAL DE AUTOEVALUACIÓN ---")
        
        from autoevaluaciones import modelo_autoevaluaciones as modelo_auto
        lista_auto = modelo_auto.Autoevaluacion()
        evaluaciones = lista_auto.listarEvaluaciones()

        if len(evaluaciones) == 0:
            print("❌ No hay autoevaluaciones creadas.")
            return

        print("\n--- AUTOEVALUACIONES DISPONIBLES ---")
        for ev in evaluaciones:
            print(f"{ev[0]}. {ev[1]} (Estado: {ev[2]})")
        
        try:
            id_evaluacion = int(input("\nSelecciona el ID de la Autoevaluación para ver su reporte: "))
        except ValueError:
            print("❌ Debes ingresar un número válido.")
            return

        lista_cal = modelo.Calificacion()
        resultado = lista_cal.calcularNotaFinal(id_evaluacion)

        if resultado is None:
            print("⚠️ Aún no hay calificaciones registradas para esta autoevaluación.")
            return

        print("\n" + "="*65)
        print(f"{'CONDICIÓN':<40} | {'PROM':<5} | {'PESO':<5} | {'APORTE':<5}")
        print("-" * 65)

        for r in resultado["reporte"]:
            print(f"{r['condicion'][:38]:<40} | {r['promedio']:<5} | {r['ponderacion']}%  | {r['aporte']:<5}")
        
        print("="*65)
        nota_final = resultado["nota_final"]
        
        texto_final = escala.obtener_escala_cualitativa(nota_final)

        print(f"\n⭐ NOTA FINAL DEL PROGRAMA: {nota_final} / 5.0")
        print(f"🏆 EQUIVALENCIA CUALITATIVA: {texto_final.upper()}")
        print("="*65)
    # --- FIN DE LA FUNCIÓN verReporteFinal() ---
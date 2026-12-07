# =====================================================================
# ARCHIVO: calificaciones/acciones_calificaciones.py
# DESCRIPCIÓN: Menú interactivo para que el evaluador ponga las notas.
# =====================================================================
from calificaciones import modelo_calificaciones as modelo
from utilidades import escala

class AccionesCalificacion:

    def consultarPendientes(self, usuario):
        print("\n--- CONSULTAR EVIDENCIAS PENDIENTES ---")
        lista = modelo.Calificacion(usuario[0])
        evaluaciones = lista.listarEvaluacionesPendientes()

        if len(evaluaciones) == 0:
            print("🎉 No tienes evidencias pendientes por evaluar en ninguna autoevaluación.")
            return

        print("\n--- PROYECTOS CON EVIDENCIAS PENDIENTES ---")
        for index, ev in enumerate(evaluaciones, start=1):
            # ev[0]=ID Evaluacion, ev[1]=Nombre Programa, ev[2]=Total Pendientes
            print(f"{index}. {ev[1]} (ID Evaluación: {ev[0]}) - {ev[2]} pendientes")
            
        try:
            opcion = int(input("\nSelecciona el número del proyecto para ver sus pendientes (0 para salir): "))
            if opcion == 0: return
            ev_seleccionada = evaluaciones[opcion - 1]
            id_evaluacion = ev_seleccionada[0]
        except:
            print("❌ Opción inválida.")
            return

        pendientes = lista.listarEvidenciasPendientes(id_evaluacion)

        print(f"\n--- EVIDENCIAS PENDIENTES DE: {ev_seleccionada[1]} ---")
        for index, ev in enumerate(pendientes, start=1):
            rol_texto = "RESPONSABLE" if ev[4] == 1 else "PAR"
            print(f"\n{index}. [{ev[1]}] - Condición: {ev[3]}")
            print(f"   Rol: {rol_texto} | Evidencia: {ev[2][:50]}...")

    def calificarEvidencias(self, usuario):
        print("\n--- REGISTRAR CALIFICACIÓN ---")
        lista = modelo.Calificacion(usuario[0])
        evaluaciones = lista.listarEvaluacionesPendientes()

        if len(evaluaciones) == 0:
            print("🎉 No tienes evidencias pendientes por calificar.")
            return

        print("\n--- PROYECTOS CON EVIDENCIAS PENDIENTES ---")
        for index, ev in enumerate(evaluaciones, start=1):
            print(f"{index}. {ev[1]} (ID Evaluación: {ev[0]}) - {ev[2]} pendientes")
            
        try:
            opcion_ev = int(input("\nSelecciona el número del proyecto a calificar (0 para salir): "))
            if opcion_ev == 0: return
            ev_seleccionada = evaluaciones[opcion_ev - 1]
            id_evaluacion = ev_seleccionada[0]
        except:
            print("❌ Opción inválida.")
            return

        pendientes = lista.listarEvidenciasPendientes(id_evaluacion)

        while True:
            print(f"\n--- EVIDENCIAS PENDIENTES DE: {ev_seleccionada[1]} ---")
            for index, ev in enumerate(pendientes, start=1):
                rol_texto = "RESPONSABLE" if ev[4] == 1 else "PAR"
                print(f"\n{index}. [{ev[1]}] - Condición: {ev[3]}")
                print(f"   Rol: {rol_texto} | Evidencia: {ev[2][:50]}...")
                
            try:
                opcion = int(input("\nSelecciona el número de la evidencia a calificar (0 para volver): "))
                if opcion == 0: return 
                if opcion < 1 or opcion > len(pendientes): continue
                evidencia_seleccionada = pendientes[opcion - 1]
                id_eval_item = evidencia_seleccionada[0]
                codigo_item = evidencia_seleccionada[1]
                break 
            except ValueError:
                print("❌ Debes ingresar un número.")

        print(f"\nCalificando Evidencia: {codigo_item} - {evidencia_seleccionada[2][:40]}...")
        
        while True:
            try:
                nota = float(input("Digita la nota (0.0 a 5.0): "))
                if nota < 0.0 or nota > 5.0:
                    print("❌ La nota debe estar entre 0.0 y 5.0.")
                    continue
                break
            except ValueError:
                print("❌ Nota inválida.")

        texto_escala = escala.obtener_escala_cualitativa(nota)
        print(f"-> Equivalencia cualitativa: {texto_escala}")

        observacion = input("Escribe una observación breve (opcional): ")
        resultado = lista.guardarCalificacion(id_eval_item, nota, observacion)
        
        if resultado[0] >= 1:
            print(f"\n✅ {resultado[1]}")
        else:
            print(f"\n❌ {resultado[1]}")

    def consultarHistorico(self, usuario):
        print("\n--- HISTÓRICO DE EVIDENCIAS EVALUADAS ---")
        lista = modelo.Calificacion(usuario[0])
        historico = lista.listarHistorico()

        if len(historico) == 0:
            print("Aún no has calificado ninguna evidencia.")
            return

        for index, ev in enumerate(historico, start=1):
            print(f"\n{index}. [{ev[0]}] - Condición: {ev[2]}")
            print(f"   Evidencia: {ev[1][:60]}...")
            print(f"   Nota: {ev[3]} | Fecha de registro: {ev[4]}")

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
            print(f"{ev[0]}. {ev[1]} (Creada: {ev[2]} | {ev[3]})")
        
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
# =====================================================================
# ARCHIVO: calificaciones/acciones_calificaciones.py
# DESCRIPCIÓN: Menú con ciclo de validación y opción para retroceder.
# =====================================================================
from calificaciones import modelo_calificaciones as modelo
from utilidades import escala

class AccionesCalificacion:

    def calificarEvidencias(self, usuario):
        print("\n--- CALIFICAR EVIDENCIAS ---")
        lista = modelo.Calificacion(usuario[0])
        pendientes = lista.listarEvidenciasPendientes()

        if len(pendientes) == 0:
            print("🎉 ¡No tienes evidencias pendientes por calificar!")
            return

        while True: # Bucle para la selección de evidencia
            print("\n--- EVIDENCIAS ASIGNADAS A TU PERFIL (0 para volver al menú) ---")
            for index, ev in enumerate(pendientes, start=1):
                rol_texto = "RESPONSABLE" if ev[4] == 1 else "PAR"
                print(f"\n{index}. [{ev[1]}] - Condición: {ev[3]}")
                print(f"   Rol: {rol_texto} | Evidencia: {ev[2][:50]}...")
                
            try:
                opcion = int(input("\nSelecciona el número de la evidencia a calificar: "))
                if opcion == 0:
                    return # Vuelve al menú principal
                
                if opcion < 1 or opcion > len(pendientes):
                    print("❌ Opción fuera de rango.")
                    continue
                
                evidencia_seleccionada = pendientes[opcion - 1]
                id_eval_item = evidencia_seleccionada[0]
                codigo_item = evidencia_seleccionada[1]
                break # Rompe el bucle para ir a calificar
                
            except ValueError:
                print("❌ Debes ingresar un número.")

        print(f"\nCalificando Evidencia: {codigo_item} - {evidencia_seleccionada[2][:40]}...")
        
        # Ciclo interactivo de la nota
        while True:
            try:
                nota_input = input("Digita la nota (0.0 a 5.0) o 'v' para volver atrás: ")
                if nota_input.lower() == 'v':
                    self.calificarEvidencias(usuario) # Llama a la función de nuevo para refrescar la lista
                    return
                
                nota = float(nota_input)
                if nota < 0.0 or nota > 5.0:
                    print("❌ La nota debe estar entre 0.0 y 5.0. Intenta de nuevo.")
                    continue
                break
            except ValueError:
                print("❌ Nota inválida. Usa números (ej. 4.5). Intenta de nuevo.")

        texto_escala = escala.obtener_escala_cualitativa(nota)
        print(f"-> Equivalencia cualitativa: {texto_escala}")

        observacion = input("Escribe una observación breve (opcional): ")
        resultado = lista.guardarCalificacion(id_eval_item, nota, observacion)
        
        if resultado[0] >= 1:
            print(f"\n✅ {resultado[1]}")
        else:
            print(f"\n❌ {resultado[1]}")
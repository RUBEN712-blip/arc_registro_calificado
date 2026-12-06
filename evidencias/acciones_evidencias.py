# =====================================================================
# ARCHIVO: evidencias/acciones_evidencias.py
# DESCRIPCIÓN: Menú jerárquico con navegación hacia atrás.
# =====================================================================
from evidencias import modelo_evidencias as modelo
from autoevaluaciones import modelo_autoevaluaciones as modelo_auto

class AccionesEvidencia:

    def cargarEvidencias(self, usuario):
        print("\n--- SUBIR EVIDENCIAS DOCUMENTALES ---")
        
        lista_auto = modelo_auto.Autoevaluacion()
        evaluaciones = lista_auto.listarEvaluaciones()

        if len(evaluaciones) == 0:
            print("❌ No hay autoevaluaciones creadas.")
            return

        # BUCLE 1: Selección de Autoevaluación
        while True:
            print("\n--- AUTOEVALUACIONES DISPONIBLES (0 para volver) ---")
            for ev in evaluaciones:
                print(f"{ev[0]}. {ev[1]} (Estado: {ev[2]})")
            
            try:
                id_evaluacion = int(input("\nSelecciona el ID de la Autoevaluación: "))
                if id_evaluacion == 0:
                    return # Sale de todo el módulo y vuelve al menú regional
                
                if not any(ev[0] == id_evaluacion for ev in evaluaciones):
                    print("❌ ID inválido. Intenta de nuevo.")
                    continue
                break # Rompe el bucle y pasa al siguiente paso
            except ValueError:
                print("❌ Debes ingresar un número válido.")

        lista_ev = modelo.Evidencia(id_evaluacion)
        condiciones = lista_ev.listarCondiciones()

        # BUCLE 2: Selección de Condición
        while True:
            print("\n--- CONDICIONES DE CALIDAD (0 para volver a Autoevaluaciones) ---")
            for cond in condiciones:
                print(f"{cond[0]}. {cond[1]}")
            
            try:
                id_condicion = int(input("\nSelecciona el número de la Condición (Ej. 4): "))
                if id_condicion == 0:
                    break # Rompe este bucle y vuelve al BUCLE 1 (Autoevaluación)
                
                if not any(c[0] == id_condicion for c in condiciones):
                    print("❌ Condición inválida. Intenta de nuevo.")
                    continue
                
                # BUCLE 3: Selección de Evidencia (dentro de la condición)
                while True:
                    items_pendientes = lista_ev.listarItemsPorCondicion(id_condicion)
                    if len(items_pendientes) == 0:
                        print(f"\n🎉 ¡Todas las evidencias de la condición {id_condicion} ya tienen archivo!")
                        break # Vuelve a pedir condición

                    print(f"\n--- EVIDENCIAS DE LA CONDICIÓN {id_condicion} (0 para volver a Condiciones) ---")
                    for index, item in enumerate(items_pendientes, start=1):
                        print(f"{index}. [{item[1]}] {item[2][:60]}...")

                    try:
                        opcion = int(input("\nSelecciona el número de la evidencia: "))
                        if opcion == 0:
                            break # Rompe este bucle y vuelve al BUCLE 2 (Condición)
                        
                        if opcion < 1 or opcion > len(items_pendientes):
                            print("❌ Opción fuera de rango.")
                            continue
                        
                        item_seleccionado = items_pendientes[opcion - 1]
                        id_eval_item = item_seleccionado[0]
                        codigo_item = item_seleccionado[1]

                        # --- CARGA DE ARCHIVO ---
                        print(f"\n--- SIMULACIÓN DE CARGA PARA EVIDENCIA {codigo_item} ---")
                        nombre_archivo = input("Nombre del archivo (0 para cancelar y volver atrás): ")
                        
                        if nombre_archivo.strip() == "0":
                            continue # Vuelve a mostrar la lista de evidencias
                        
                        if nombre_archivo.strip() == "":
                            print("❌ El nombre del archivo no puede estar vacío.")
                            continue

                        resultado = lista_ev.subirEvidencia(id_eval_item, nombre_archivo)
                        if resultado[0] >= 1:
                            print(f"\n✅ {resultado[1]}")
                            print(f"Archivo: {nombre_archivo} asignado a la evidencia {codigo_item}.")
                            # Si sube con éxito, se queda en el bucle para subir otra o poner 0 para salir

                    except ValueError:
                        print("❌ Debes ingresar un número.")
                
            except ValueError:
                print("❌ Debes ingresar un número válido.")
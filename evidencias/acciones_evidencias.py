# =====================================================================
# ARCHIVO: evidencias/acciones_evidencias.py
# DESCRIPCIÓN: Menú con navegación, validaciones e indicadores de estado.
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

        while True:
            print("\n--- AUTOEVALUACIONES DISPONIBLES (0 para volver) ---")
            for ev in evaluaciones:
                print(f"{ev[0]}. {ev[1]} (Creada: {ev[2]} | {ev[3]})")
            
            try:
                id_evaluacion = int(input("\nSelecciona el ID de la Autoevaluación: "))
                if id_evaluacion == 0:
                    return 
                
                if not any(ev[0] == id_evaluacion for ev in evaluaciones):
                    print("❌ ID inválido. Intenta de nuevo.")
                    continue
                break 
            except ValueError:
                print("❌ Debes ingresar un número válido.")

        lista_ev = modelo.Evidencia(id_evaluacion)
        
        # Llamamos a la nueva función que trae el progreso
        condiciones_progreso = lista_ev.listarCondicionesConProgreso()

        while True:
            print("\n--- CONDICIONES DE CALIDAD (0 para volver a Autoevaluaciones) ---")
            for cond in condiciones_progreso:
                # cond[0]=ID, cond[1]=Nombre, cond[2]=Total, cond[3]=Subidos
                id_c = cond[0]
                nombre = cond[1]
                total = cond[2]
                subidos = cond[3]

                # Lógica visual para el estado
                if total == 0:
                    estado = "[⚠️ Sin ítems]"
                elif subidos == 0:
                    estado = f"[⏳ Pendiente - 0/{total}]"
                elif subidos == total:
                    estado = "[✅ Completada]"
                else:
                    estado = f"[⏳ En Proceso - {subidos}/{total}]"

                print(f"{id_c}. {nombre} {estado}")
            
            try:
                id_condicion = int(input("\nSelecciona el número de la Condición (Ej. 4): "))
                if id_condicion == 0:
                    break 
                
                # Verificamos si la condición elegida existe
                cond_elegida = next((c for c in condiciones_progreso if c[0] == id_condicion), None)
                if not cond_elegida:
                    print("❌ Condición inválida. Intenta de nuevo.")
                    continue

                # Si la condición ya está 100% completada, avisamos y no entramos
                if cond_elegida[2] > 0 and cond_elegida[2] == cond_elegida[3]:
                    print(f"\n✅ La condición '{cond_elegida[1]}' ya tiene todas sus evidencias subidas.")
                    continue
                
                while True:
                    items_pendientes = lista_ev.listarItemsPorCondicion(id_condicion)
                    if len(items_pendientes) == 0:
                        print(f"\n✅ ¡Todas las evidencias de la condición {id_condicion} ya tienen archivo!")
                        break 

                    print(f"\n--- EVIDENCIAS DE LA CONDICIÓN {id_condicion} (0 para volver a Condiciones) ---")
                    for index, item in enumerate(items_pendientes, start=1):
                        print(f"{index}. [{item[1]}] {item[2][:60]}...")

                    try:
                        opcion = int(input("\nSelecciona el número de la evidencia: "))
                        if opcion == 0:
                            break 
                        
                        if opcion < 1 or opcion > len(items_pendientes):
                            print("❌ Opción fuera de rango.")
                            continue
                        
                        item_seleccionado = items_pendientes[opcion - 1]
                        id_eval_item = item_seleccionado[0]
                        codigo_item = item_seleccionado[1]

                        print(f"\n--- SIMULACIÓN DE CARGA PARA EVIDENCIA {codigo_item} ---")
                        nombre_archivo = input("Nombre del archivo (0 para cancelar y volver atrás): ")
                        
                        if nombre_archivo.strip() == "0":
                            continue 
                        
                        if nombre_archivo.strip() == "":
                            print("❌ El nombre del archivo no puede estar vacío.")
                            continue

                        resultado = lista_ev.subirEvidencia(id_eval_item, nombre_archivo)
                        if resultado[0] >= 1:
                            print(f"\n✅ {resultado[1]}")
                            print(f"Archivo: {nombre_archivo} asignado a la evidencia {codigo_item}.")
                            
                            # Refrescamos los datos para que el menú de condiciones se actualice en la próxima vuelta
                            condiciones_progreso = lista_ev.listarCondicionesConProgreso()

                    except ValueError:
                        print("❌ Debes ingresar un número.")
                
            except ValueError:
                print("❌ Debes ingresar un número válido.")
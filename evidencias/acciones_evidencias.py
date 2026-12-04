# =====================================================================
# ARCHIVO: evidencias/acciones_evidencias.py
# DESCRIPCIÓN: Menú interactivo para la carga de evidencias.
# =====================================================================
from evidencias import modelo_evidencias as modelo
from autoevaluaciones import modelo_autoevaluaciones as modelo_auto

class AccionesEvidencia:

    def cargarEvidencias(self, usuario):
        print("\n--- SUBIR EVIDENCIAS DOCUMENTALES ---")
        
        # 1. Listamos las autoevaluaciones creadas
        lista_auto = modelo_auto.Autoevaluacion()
        evaluaciones = lista_auto.listarEvaluaciones()

        if len(evaluaciones) == 0:
            print("❌ No hay autoevaluaciones creadas. Debes crear una primero en la opción 2.")
            return

        print("\n--- AUTOEVALUACIONES DISPONIBLES ---")
        for ev in evaluaciones:
            # ev[0]=ID Evaluacion, ev[1]=Nombre Programa, ev[2]=Estado
            print(f"{ev[0]}. {ev[1]} (Estado: {ev[2]})")
        
        try:
            id_evaluacion = int(input("\nSelecciona el número de la Autoevaluación: "))
        except ValueError:
            print("❌ Debes ingresar un número válido.")
            return

        # 2. Buscamos los ítems de esa evaluación que no tienen evidencia
        lista_ev = modelo.Evidencia(id_evaluacion)
        items_pendientes = lista_ev.listarItemsSinEvidencia()

        if len(items_pendientes) == 0:
            print("🎉 ¡Todos los ítems de esta evaluación ya tienen evidencia subida!")
            return

        print("\n--- ÍTEMS PENDIENTES POR SUBIR EVIDENCIA ---")
        for index, item in enumerate(items_pendientes[:5], start=1): # Mostramos los primeros 5 para no saturar
            print(f"{index}. [{item[1]}] {item[2][:60]}...")

        try:
            opcion = int(input("\nSelecciona el número del ítem para subir el archivo: "))
            if opcion < 1 or opcion > len(items_pendientes[:5]):
                print("❌ Opción fuera de rango.")
                return
            
            item_seleccionado = items_pendientes[opcion - 1]
            id_eval_item = item_seleccionado[0]
        except ValueError:
            print("❌ Debes ingresar un número válido.")
            return

        print("\n--- SIMULACIÓN DE CARGA ---")
        nombre_archivo = input("Escribe el nombre del archivo (ej. acta_reunion.pdf): ")
        
        if nombre_archivo.strip() == "":
            print("❌ El nombre del archivo no puede estar vacío.")
            return

        resultado = lista_ev.subirEvidencia(id_eval_item, nombre_archivo)

        if resultado[0] >= 1:
            print(f"\n✅ {resultado[1]}")
            print(f"Archivo simulado: {nombre_archivo}")
            print("El sistema ya habilitó este ítem para que los 4 evaluadores lo califiquen.")
        else:
            print(f"\n❌ {resultado[1]}")
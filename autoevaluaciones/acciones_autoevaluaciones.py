# =====================================================================
# ARCHIVO: autoevaluaciones/acciones_autoevaluaciones.py
# =====================================================================
from autoevaluaciones import modelo_autoevaluaciones as modelo

class AccionesAutoevaluacion:

    def abrirAutoevaluacion(self, usuario):
        print("\n--- ABRIR AUTOEVALUACIÓN ---")
        lista = modelo.Autoevaluacion()
        registros = lista.listarRegistrosCalificados()
        
        if len(registros) == 0:
            print("❌ No hay registros calificados creados.")
            return

        for index, reg in enumerate(registros, start=1):
            print(f"{index}. {reg[1]} (Vence: {reg[2]})")
        
        try:
            opcion = int(input("\nSelecciona el número del registro: "))
            id_registro = registros[opcion - 1][0]
        except:
            return

        evaluacion = modelo.Autoevaluacion(id_registro, usuario[0], usuario[5])
        resultado = evaluacion.crearAutoevaluacion()

        if resultado[0] >= 1:
            print(f"\n✅ Autoevaluación ID {resultado[1]} abierta correctamente.")
            self.menuAsignacion(resultado[1], usuario[5])

    def menuAsignacion(self, id_evaluacion, id_centro):
        print("\n--- ASIGNACIÓN AUTOMÁTICA DE EVALUADORES ---")
        lista = modelo.Autoevaluacion()
        resultado = lista.asignarEvaluadoresAutomatico(id_evaluacion, id_centro)
        
        if resultado["asignados"] > 0:
            print(f"Asignación completada. Se asignaron {resultado['asignados']} evaluadores a {resultado['items_procesados']} evidencias.")
        else:
            print("⚠️ No se asignaron evaluadores automáticamente. Usa la opción manual.")

    def asignarEvaluadoresManual(self, usuario):
        print("\n--- ASIGNACIÓN MANUAL DE EVALUADORES ---")
        lista = modelo.Autoevaluacion()
        evaluaciones = lista.listarEvaluaciones()

        if len(evaluaciones) == 0:
            print("❌ No hay autoevaluaciones creadas.")
            return

        print("\n--- AUTOEVALUACIONES DISPONIBLES ---")
        for ev in evaluaciones:
            print(f"{ev[0]}. {ev[1]} (Creada: {ev[2]} | {ev[3]})")
        
        try:
            id_evaluacion = int(input("\nSelecciona el ID de la Autoevaluación: "))
        except:
            return

        items = lista.listarItemsConEstadoAsignacion(id_evaluacion)

        print("\n--- EVIDENCIAS Y SU ESTADO DE ASIGNACIÓN ---")
        for index, item in enumerate(items[:15], start=1):
            estado = "✅ Completa (4/4)" if item[3] >= 4 else f"⏳ Faltan {4 - item[3]} (Tiene {item[3]}/4)"
            print(f"{index}. [{item[1]}] {item[2][:50]}... -> {estado}")

        try:
            opcion = int(input("\nSelecciona el número de la evidencia a configurar (0 para salir): "))
            if opcion == 0: return
            item_seleccionado = items[opcion - 1]
            id_eval_item = item_seleccionado[0]
            codigo = item_seleccionado[1]
        except:
            return

        # --- FILTRAR USUARIOS Y MOSTRAR ROLES REQUERIDOS SIN LOS PARÉNTESIS ---
        roles_req = lista.obtenerRolesRequeridosItem(id_eval_item)
        print(f"\n--- EVIDENCIA: {codigo} ---")
        print("Roles exigidos por la matriz oficial:")
        for r in roles_req:
            # Aquí quitamos el (RESPONSABLE) y el (PAR)
            print(f" - {r[0]}")

        usuarios = lista.listarUsuariosFiltradosPorRol(usuario[5], id_eval_item)
        
        if len(usuarios) == 0:
            print("\n⚠️ No hay usuarios en tu centro que coincidan con estos roles.")
            return

        print("\n--- USUARIOS DISPONIBLES PARA ESTA EVIDENCIA ---")
        for u in usuarios:
            print(f"{u[0]}. {u[1]} {u[2]} ({u[3]})")

        print(f"\nConfigurando los 4 evaluadores para: {codigo}")
        print("NOTA: El Evaluador 1 será el RESPONSABLE DIRECTO.")

        try:
            id_responsable = int(input("ID del Evaluador 1 (Responsable): "))
            id_par1 = int(input("ID del Evaluador 2 (Par): "))
            id_par2 = int(input("ID del Evaluador 3 (Par): "))
            id_par3 = int(input("ID del Evaluador 4 (Par): "))
        except:
            print("❌ IDs inválidos.")
            return

        # 1. Validar que no repitan al mismo usuario
        if len(set([id_responsable, id_par1, id_par2, id_par3])) < 4:
            print("\n❌ Error: Has repetido a algún evaluador. Deben ser 4 personas diferentes.")
            return

        # 2. NUEVA VALIDACIÓN: Que los IDs pertenezcan a la lista filtrada
        ids_permitidos = [u[0] for u in usuarios]
        if (id_responsable not in ids_permitidos or id_par1 not in ids_permitidos or 
            id_par2 not in ids_permitidos or id_par3 not in ids_permitidos):
            print("\n❌ Error: Uno o más IDs no son válidos. Debes elegir solo de la lista mostrada.")
            return

        # Limpiamos y asignamos
        lista.limpiarAsignacionesItem(id_eval_item)

        res1 = lista.asignarEvaluadorManual(id_eval_item, id_responsable, 1)
        res2 = lista.asignarEvaluadorManual(id_eval_item, id_par1, 0)
        res3 = lista.asignarEvaluadorManual(id_eval_item, id_par2, 0)
        res4 = lista.asignarEvaluadorManual(id_eval_item, id_par3, 0)

        if res1 and res2 and res3 and res4:
            print(f"\n✅ ¡Los 4 evaluadores fueron asignados a la evidencia {codigo}!")
        else:
            print("\n⚠️ Alguno de los evaluadores no se pudo asignar. Verifica los IDs.")
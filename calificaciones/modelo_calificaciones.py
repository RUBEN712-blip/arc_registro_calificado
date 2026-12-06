# =====================================================================
# ARCHIVO: calificaciones/modelo_calificaciones.py
# DESCRIPCIÓN: Lógica para consultar evidencias, guardar notas y 
# calcular la ponderación final del programa.
# =====================================================================
from basededatos import conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Calificacion:
    def __init__(self, idUsuario=""):
        self.idUsuario = idUsuario

    # --- INICIO DE LA FUNCIÓN listarEvidenciasPendientes() ---
    def listarEvidenciasPendientes(self):
        # Busca evidencias que YA TIENEN ARCHIVO SUBIDO y que están asignadas a este evaluador
        sql = """
            SELECT ae.idEvaluacionItem_FK, i.nombre_item, c.nombreCondicion, ae.es_responsable_principal
            FROM asignacion_evaluador ae
            INNER JOIN evaluacion_item ei ON ae.idEvaluacionItem_FK = ei.idEvaluacionItem
            INNER JOIN items i ON ei.idItem_FK = i.idItem
            INNER JOIN condicion c ON i.idCondicion_FK = c.idCondicion
            INNER JOIN evidencias ev ON ei.idEvaluacionItem = ev.idEvaluacionItem_FK
            LEFT JOIN calificacion_detalle cd 
                ON ae.idEvaluacionItem_FK = cd.idEvaluacionItem_FK AND ae.idEvaluador_FK = cd.idEvaluador_FK
            WHERE ae.idEvaluador_FK = %s AND cd.idDetalle IS NULL
        """
        cursor.execute(sql, (self.idUsuario,))
        return cursor.fetchall()
    # --- FIN DE LA FUNCIÓN listarEvidenciasPendientes() ---

    # --- INICIO DE LA FUNCIÓN guardarCalificacion() ---
    def guardarCalificacion(self, idEvaluacionItem, nota, observacion):
        sql = """
            INSERT INTO calificacion_detalle 
            (idEvaluacionItem_FK, idEvaluador_FK, calificacion, observacion) 
            VALUES (%s, %s, %s, %s)
        """
        try:
            cursor.execute(sql, (idEvaluacionItem, self.idUsuario, nota, observacion))
            database.commit()
            self.actualizarPromedio(idEvaluacionItem)
            return [1, "Calificación guardada exitosamente."]
        except Exception as e:
            return [0, f"Error al guardar: {e}"]
    # --- FIN DE LA FUNCIÓN guardarCalificacion() ---

    # --- INICIO DE LA FUNCIÓN actualizarPromedio() ---
    def actualizarPromedio(self, idEvaluacionItem):
        # Calcula el promedio de las notas que llevan los evaluadores para este ítem
        sql = "SELECT AVG(calificacion), COUNT(idDetalle) FROM calificacion_detalle WHERE idEvaluacionItem_FK = %s"
        cursor.execute(sql, (idEvaluacionItem,))
        res = cursor.fetchone()
        
        if res and res[0] is not None:
            promedio = round(float(res[0]), 2)
            cantidad = res[1]
            cursor.execute("UPDATE evaluacion_item SET calificacion_promedio = %s, cantidad_evaluadores = %s WHERE idEvaluacionItem = %s", (promedio, cantidad, idEvaluacionItem))
            database.commit()
    # --- FIN DE LA FUNCIÓN actualizarPromedio() ---

    # --- INICIO DE LA FUNCIÓN calcularNotaFinal() ---
    # PROPÓSITO: Calcula el promedio por condición y aplica el porcentaje de ponderación.
    def calcularNotaFinal(self, id_evaluacion):
        # 1. Buscamos el promedio de cada condición en esta evaluación
        sql = """
            SELECT c.idCondicion, c.nombreCondicion, c.ponderacion, AVG(ei.calificacion_promedio) as promedio
            FROM condicion c
            INNER JOIN items i ON c.idCondicion = i.idCondicion_FK
            INNER JOIN evaluacion_item ei ON i.idItem = ei.idItem_FK
            WHERE ei.idEvaluacion_FK = %s AND ei.calificacion_promedio IS NOT NULL
            GROUP BY c.idCondicion, c.nombreCondicion, c.ponderacion
            ORDER BY c.idCondicion
        """
        cursor.execute(sql, (id_evaluacion,))
        resultados = cursor.fetchall()

        if not resultados:
            return None # No hay notas aún

        nota_total = 0.0
        reporte = []

        # 2. Calculamos la ponderación matemática
        for fila in resultados:
            id_cond = fila[0]
            nombre_cond = fila[1]
            ponderacion = float(fila[2])
            promedio_cond = float(fila[3])

            # La fórmula es: (Promedio * Porcentaje) / 100
            aporte = (promedio_cond * ponderacion) / 100.0
            nota_total += aporte

            reporte.append({
                "id": id_cond,
                "condicion": nombre_cond,
                "promedio": round(promedio_cond, 2),
                "ponderacion": ponderacion,
                "aporte": round(aporte, 2)
            })

        return {
            "reporte": reporte,
            "nota_final": round(nota_total, 2)
        }
    # --- FIN DE LA FUNCIÓN calcularNotaFinal() ---
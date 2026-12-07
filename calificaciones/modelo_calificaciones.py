# =====================================================================
# ARCHIVO: calificaciones/modelo_calificaciones.py
# DESCRIPCIÓN: Lógica para consultar evidencias, guardar notas y calcular promedios.
# =====================================================================
from basededatos import conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Calificacion:
    def __init__(self, idUsuario=""):
        self.idUsuario = idUsuario

    # --- NUEVA FUNCIÓN: Lista las evaluaciones que tienen pendientes ---
    def listarEvaluacionesPendientes(self):
        sql = """
            SELECT e.idEvaluacion, p.nombrePrograma, COUNT(ae.idEvaluacionItem_FK) as total_pendientes
            FROM asignacion_evaluador ae
            INNER JOIN evaluacion_item ei ON ae.idEvaluacionItem_FK = ei.idEvaluacionItem
            INNER JOIN evaluacion e ON ei.idEvaluacion_FK = e.idEvaluacion
            INNER JOIN programaformacion p ON e.idPrograma_FK = p.idPrograma
            INNER JOIN evidencias ev ON ei.idEvaluacionItem = ev.idEvaluacionItem_FK
            LEFT JOIN calificacion_detalle cd 
                ON ae.idEvaluacionItem_FK = cd.idEvaluacionItem_FK AND ae.idEvaluador_FK = cd.idEvaluador_FK
            WHERE ae.idEvaluador_FK = %s AND cd.idDetalle IS NULL
            GROUP BY e.idEvaluacion, p.nombrePrograma
        """
        cursor.execute(sql, (self.idUsuario,))
        return cursor.fetchall()

    # --- ACTUALIZADA: Pide el id_evaluacion para filtrar ---
    def listarEvidenciasPendientes(self, id_evaluacion):
        sql = """
            SELECT ae.idEvaluacionItem_FK, i.codigo, i.nombre_item, c.nombreCondicion, ae.es_responsable_principal
            FROM asignacion_evaluador ae
            INNER JOIN evaluacion_item ei ON ae.idEvaluacionItem_FK = ei.idEvaluacionItem
            INNER JOIN items i ON ei.idItem_FK = i.idItem
            INNER JOIN condicion c ON i.idCondicion_FK = c.idCondicion
            INNER JOIN evidencias ev ON ei.idEvaluacionItem = ev.idEvaluacionItem_FK
            LEFT JOIN calificacion_detalle cd 
                ON ae.idEvaluacionItem_FK = cd.idEvaluacionItem_FK AND ae.idEvaluador_FK = cd.idEvaluador_FK
            WHERE ae.idEvaluador_FK = %s AND ei.idEvaluacion_FK = %s AND cd.idDetalle IS NULL
            ORDER BY i.codigo
        """
        cursor.execute(sql, (self.idUsuario, id_evaluacion))
        return cursor.fetchall()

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

    def actualizarPromedio(self, idEvaluacionItem):
        sql = "SELECT AVG(calificacion), COUNT(idDetalle) FROM calificacion_detalle WHERE idEvaluacionItem_FK = %s"
        cursor.execute(sql, (idEvaluacionItem,))
        res = cursor.fetchone()
        
        if res and res[0] is not None:
            promedio = round(float(res[0]), 2)
            cantidad = res[1]
            cursor.execute("UPDATE evaluacion_item SET calificacion_promedio = %s, cantidad_evaluadores = %s WHERE idEvaluacionItem = %s", (promedio, cantidad, idEvaluacionItem))
            database.commit()

    def listarHistorico(self):
        sql = """
            SELECT i.codigo, i.nombre_item, c.nombreCondicion, cd.calificacion, cd.fecha_registro
            FROM calificacion_detalle cd
            INNER JOIN evaluacion_item ei ON cd.idEvaluacionItem_FK = ei.idEvaluacionItem
            INNER JOIN items i ON ei.idItem_FK = i.idItem
            INNER JOIN condicion c ON i.idCondicion_FK = c.idCondicion
            WHERE cd.idEvaluador_FK = %s
            ORDER BY cd.fecha_registro DESC
        """
        cursor.execute(sql, (self.idUsuario,))
        return cursor.fetchall()

    def calcularNotaFinal(self, id_evaluacion):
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
            return None

        nota_total = 0.0
        reporte = []

        for fila in resultados:
            id_cond = fila[0]
            nombre_cond = fila[1]
            ponderacion = float(fila[2])
            promedio_cond = float(fila[3])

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
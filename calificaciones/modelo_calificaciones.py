# =====================================================================
# ARCHIVO: calificaciones/modelo_calificaciones.py
# =====================================================================
from basededatos import conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Calificacion:
    def __init__(self, idUsuario=""):
        self.idUsuario = idUsuario

    def listarEvidenciasPendientes(self):
        sql = """
            SELECT ae.idEvaluacionItem_FK, i.nombre_item, c.nombreCondicion, ae.es_responsable_principal
            FROM asignacion_evaluador ae
            INNER JOIN evaluacion_item ei ON ae.idEvaluacionItem_FK = ei.idEvaluacionItem
            INNER JOIN items i ON ei.idItem_FK = i.idItem
            INNER JOIN condicion c ON i.idCondicion_FK = c.idCondicion
            LEFT JOIN calificacion_detalle cd 
                ON ae.idEvaluacionItem_FK = cd.idEvaluacionItem_FK AND ae.idEvaluador_FK = cd.idEvaluador_FK
            WHERE ae.idEvaluador_FK = %s AND cd.idDetalle IS NULL
        """
        cursor.execute(sql, (self.idUsuario,))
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
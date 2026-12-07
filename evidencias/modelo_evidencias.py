# =====================================================================
# ARCHIVO: evidencias/modelo_evidencias.py
# DESCRIPCIÓN: Lógica para cargar y listar las evidencias documentales.
# =====================================================================
from basededatos import conexion
import datetime

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Evidencia:
    def __init__(self, idEvaluacion=""):
        self.idEvaluacion = idEvaluacion

    # --- NUEVA FUNCIÓN: LISTAR CONDICIONES CON PROGRESO ---
    def listarCondicionesConProgreso(self):
        # Esta consulta SQL cuenta cuántos ítems tiene cada condición y cuántos ya tienen evidencia
        sql = """
            SELECT 
                c.idCondicion, 
                c.nombreCondicion, 
                COUNT(DISTINCT i.idItem) AS total_items,
                COUNT(DISTINCT e.idEvidencia) AS items_subidos
            FROM condicion c
            LEFT JOIN items i ON c.idCondicion = i.idCondicion_FK
            LEFT JOIN evaluacion_item ei ON i.idItem = ei.idItem_FK AND ei.idEvaluacion_FK = %s
            LEFT JOIN evidencias e ON ei.idEvaluacionItem = e.idEvaluacionItem_FK
            GROUP BY c.idCondicion, c.nombreCondicion
            ORDER BY c.idCondicion
        """
        cursor.execute(sql, (self.idEvaluacion,))
        return cursor.fetchall()

    # --- MANTENEMOS LA FUNCIÓN PARA LISTAR LOS ÍTEMS DE UNA CONDICIÓN ---
    def listarItemsPorCondicion(self, id_condicion):
        sql = """
            SELECT ei.idEvaluacionItem, i.codigo, i.nombre_item
            FROM evaluacion_item ei
            INNER JOIN items i ON ei.idItem_FK = i.idItem
            LEFT JOIN evidencias e ON ei.idEvaluacionItem = e.idEvaluacionItem_FK
            WHERE ei.idEvaluacion_FK = %s AND i.idCondicion_FK = %s AND e.idEvidencia IS NULL
            ORDER BY i.codigo
        """
        cursor.execute(sql, (self.idEvaluacion, id_condicion))
        return cursor.fetchall()

    def subirEvidencia(self, idEvaluacionItem, nombre_archivo):
        fecha_hoy = datetime.date.today()
        ruta_simulada = f"/uploads/evidencias/{nombre_archivo}"

        sql = """
            INSERT INTO evidencias 
            (idEvaluacionItem_FK, nombre_archivo, ruta_archivo, fecha_carga) 
            VALUES (%s, %s, %s, %s)
        """
        try:
            cursor.execute(sql, (idEvaluacionItem, nombre_archivo, ruta_simulada, fecha_hoy))
            database.commit()
            return [1, "Evidencia cargada exitosamente."]
        except Exception as e:
            return [0, f"Error al subir: {e}"]
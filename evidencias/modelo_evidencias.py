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

    # --- INICIO DE LA FUNCIÓN listarItemsSinEvidencia() ---
    # PROPÓSITO: Muestra los ítems de una autoevaluación que AÚN NO tienen archivo subido.
    def listarItemsSinEvidencia(self):
        sql = """
            SELECT ei.idEvaluacionItem, c.nombreCondicion, i.nombre_item
            FROM evaluacion_item ei
            INNER JOIN items i ON ei.idItem_FK = i.idItem
            INNER JOIN condicion c ON i.idCondicion_FK = c.idCondicion
            LEFT JOIN evidencias e ON ei.idEvaluacionItem = e.idEvaluacionItem_FK
            WHERE ei.idEvaluacion_FK = %s AND e.idEvidencia IS NULL
        """
        cursor.execute(sql, (self.idEvaluacion,))
        return cursor.fetchall()
    # --- FIN DE LA FUNCIÓN listarItemsSinEvidencia() ---

    # --- INICIO DE LA FUNCIÓN subirEvidencia() ---
    # PROPÓSITO: Guarda el registro del archivo subido en la base de datos.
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
    # --- FIN DE LA FUNCIÓN subirEvidencia() ---
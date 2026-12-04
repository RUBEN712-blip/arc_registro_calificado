# =====================================================================
# ARCHIVO: autoevaluaciones/modelo_autoevaluaciones.py
# DESCRIPCIÓN: Lógica para abrir autoevaluaciones y asignar evaluadores.
# =====================================================================
from basededatos import conexion
import datetime

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Autoevaluacion:
    def __init__(self, idRegistro="", idUsuario="", idCentro=""):
        self.idRegistro = idRegistro
        self.idUsuario = idUsuario
        self.idCentro = idCentro

    def listarRegistrosCalificados(self):
        # Muestra los registros que ya existen y su fecha de vencimiento
        sql = """
            SELECT r.idRegistro, p.nombrePrograma, r.fechaVencimiento 
            FROM registrocalificado r
            INNER JOIN programaformacion p ON r.idPrograma = p.idPrograma
            ORDER BY r.idRegistro
        """
        cursor.execute(sql)
        return cursor.fetchall()

    # --- FUNCIÓN QUE FALTABA ---
    def listarEvaluaciones(self):
        # Muestra las evaluaciones que ya se han creado (útil para subir evidencias)
        sql = """
            SELECT e.idEvaluacion, p.nombrePrograma, e.estadoEvaluacion 
            FROM evaluacion e
            INNER JOIN programaformacion p ON e.idPrograma_FK = p.idPrograma
            ORDER BY e.idEvaluacion
        """
        cursor.execute(sql)
        return cursor.fetchall()
    # ---------------------------

    def crearAutoevaluacion(self):
        fecha_hoy = datetime.date.today()
        cursor.execute("SELECT idPrograma FROM registrocalificado WHERE idRegistro = %s", (self.idRegistro,))
        resultado = cursor.fetchone()
        
        if not resultado:
            return [0, "Registro no encontrado"]

        id_programa = resultado[0]
        sql = """
            INSERT INTO evaluacion 
            (estadoEvaluacion, fecha_creacion, idPrograma_FK, idCentro_FK) 
            VALUES ('En Proceso', %s, %s, %s)
        """
        valores = (fecha_hoy, id_programa, self.idCentro)

        try:
            cursor.execute(sql, valores)
            database.commit()
            id_evaluacion = cursor.lastrowid
            self.cargarItemsEvaluacion(id_evaluacion)
            return [cursor.rowcount, id_evaluacion]
        except Exception as e:
            return [0, f"Error: {e}"]

    def cargarItemsEvaluacion(self, id_evaluacion):
        cursor.execute("SELECT idItem FROM items")
        items = cursor.fetchall()
        sql = """
            INSERT INTO evaluacion_item 
            (idEvaluacion_FK, idItem_FK, cantidad_evaluadores) 
            VALUES (%s, %s, 0)
        """
        for item in items:
            cursor.execute(sql, (id_evaluacion, item[0]))
        database.commit()

    def listarUsuariosParaEvaluar(self):
        sql = "SELECT idUsuario, decrypt_data(nombres), decrypt_data(apellidos), idRol FROM usuario WHERE estado = 'Activo'"
        cursor.execute(sql)
        return cursor.fetchall()

    def asignarEvaluador(self, id_evaluacion_item, id_evaluador, es_responsable):
        sql = """
            INSERT INTO asignacion_evaluador 
            (idEvaluacionItem_FK, idEvaluador_FK, es_responsable_principal) 
            VALUES (%s, %s, %s)
        """
        try:
            cursor.execute(sql, (id_evaluacion_item, id_evaluador, es_responsable))
            if es_responsable == 0:
                cursor.execute("UPDATE evaluacion_item SET cantidad_evaluadores = cantidad_evaluadores + 1 WHERE idEvaluacionItem = %s", (id_evaluacion_item,))
            database.commit()
            return [1, "Evaluador asignado"]
        except Exception as e:
            return [0, f"Error: {e}"]

    def listarItemsEvaluacion(self, id_evaluacion):
        sql = """
            SELECT ei.idEvaluacionItem, i.idItem, i.nombre_item
            FROM evaluacion_item ei
            INNER JOIN items i ON ei.idItem_FK = i.idItem
            WHERE ei.idEvaluacion_FK = %s
            ORDER BY ei.idEvaluacionItem
        """
        cursor.execute(sql, (id_evaluacion,))
        return cursor.fetchall()